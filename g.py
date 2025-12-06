from antlr4 import *
from antlr4.error.ErrorListener import ErrorListener
import sys
import numpy as np
from functools import reduce
from gLexer import gLexer
from gParser import gParser
from gVisitor import gVisitor

class SyntaxErrorListener(ErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        if "extraneous input" in msg:
            raise Exception(f"Error sintàctic: s’ha trobat un símbol inesperat '{offendingSymbol.text}'")
        elif "missing" in msg:
            raise Exception(f"Error sintàctic: falta un element esperat")
        elif "no viable alternative" in msg:
            raise Exception(f"Error sintàctic: expressió no vàlida prop de '{offendingSymbol.text}'")
        else:
            raise Exception(f"Error sintàctic: {msg}")

class EvalVisitor(gVisitor):
    def __init__(self):
        self.variables = {}
        self.funcions = {}
        self.pila = []

    def visitRoot(self, ctx: gParser.RootContext):
        self.pila.clear()
        for child in ctx.getChildren():
            self.visit(child)

        if self.pila:
            arr = self.pila[-1]
            if not isinstance(arr, np.ndarray):
                arr = np.array([arr])
            print(' '.join('_' + str(abs(x)) if x < 0 else str(x) for x in arr.flatten()))


    def executaFuncio(self, nomFunc):
        cosFunc = self.funcions[nomFunc]
        if isinstance(cosFunc, gParser.ComposicioContext):
            self.visit(cosFunc.funcio(1))
            self.visit(cosFunc.funcio(0))

        else:
            self.visit(cosFunc)
            

    def visitAssignacioFuncio(self, ctx:gParser.AssignacioFuncioContext):
        nomVariable = ctx.ID().getText()
        cosFunc = ctx.funcio()
        self.funcions[nomVariable] = cosFunc
        self.pila.clear()


    def visitAssignacioVariable(self, ctx:gParser.AssignacioVariableContext):
        nomVariable = ctx.ID().getText()
        self.visit(ctx.expressio())
        valor = self.pila.pop()
        self.variables[nomVariable] = valor
        self.pila.clear()


    def visitExpressions(self, ctx:gParser.ExpressionsContext):
        return self.visit(ctx.expressio())


    def visitOpSimple(self, ctx:gParser.OpSimpleContext):
        operador = self.visit(ctx.operadorU())
        if operador is not None:
            p = self.pila.pop()
            self.pila.append(operador(p))
    

    def visitOpIdentitat(self, ctx:gParser.OpIdentitatContext):
        self.visit(ctx.expressio())
        operador = self.visit(ctx.operadorB())
        p = operador(self.pila.pop(), self.pila.pop())
        self.pila.append(p)        
    

    def visitComposicio(self, ctx:gParser.ComposicioContext):
        self.visitChildren(ctx.funcio(1))
        self.visitChildren(ctx.funcio(0))


    def visitEsLlista(self, ctx:gParser.EsLlistaContext):
        return self.visit(ctx.llista())


    def visitAgrupacio(self, ctx:gParser.AgrupacioContext):
        return self.visit(ctx.expressio())


    def visitOperacioUnaria(self, ctx:gParser.OperacioUnariaContext):
        if ctx.operadorU().ID():
            nomFunc = ctx.operadorU().ID().getText()
            if nomFunc in self.funcions:        
                self.visit(ctx.expressio())
                self.executaFuncio(nomFunc)
            elif nomFunc in self.variables:
                raise Exception(f"aplicació de funció no callable — '{nomFunc}' és una variable, no una funció")
            else:
                raise Exception("La funció/variable no està definida")

        else:
            self.visit(ctx.expressio())
            self.visit(ctx.operadorU())
            

    def visitOperacioBinaria(self, ctx:gParser.OperacioBinariaContext):
        self.visit(ctx.expressio(0))
        self.visit(ctx.expressio(1))
        operador = self.visit(ctx.operadorB())
        
        t = self.pila.pop()
        b = self.pila.pop()
        try:
            resultat = operador(b, t)
        except ValueError as e:
            if "operands could not be broadcast together" in str(e):
                raise Exception("length error")
            else: 
                raise
        except IndexError:
            raise Exception("índex fora de rang")
        self.pila.append(resultat)

   
    def visitLlista(self, ctx:gParser.LlistaContext):
        vals = [int(num.getText().replace('_', '-')) for num in ctx.NUM()]  
        self.pila.append(np.array(vals))

    
    def visitIdentificador(self, ctx:gParser.IdentificadorContext):
        nom = ctx.getText()
        if nom in self.variables:
            self.pila.append(self.variables[nom])
        elif nom in self.funcions:
            self.executaFuncio(nom)
        else:
            raise Exception("La funció/variable no està definida")


    def visitOperadorB(self, ctx:gParser.OperadorBContext):
        if ctx.getChildCount() == 2 and ctx.getChild(1).getText() == '~':
            op_bin = self.visitOpBinari(ctx.opBinari())
            return lambda a, b: op_bin(b, a)
            
        elif ctx.opBinari():
            return self.visit(ctx.opBinari())


    def visitOperadorU(self, ctx:gParser.OperadorUContext):        
        if ctx.opUnari():
            op_unari = self.visit(ctx.opUnari())  
            self.pila.append(op_unari(self.pila.pop()))
            
        elif ctx.opBinari() and ctx.adverbi():
            adverbi = ctx.adverbi().getText()
            func_binaria = self.visitOpBinari(ctx.opBinari())
            p = self.pila.pop()
            if adverbi == ':':  
                self.pila.append(func_binaria(p, p))
            elif adverbi == '/': 
                self.pila.append(reduce(lambda x, y: func_binaria(x, y), p) if isinstance(p, (list, np.ndarray)) else p)
            
        elif ctx.ID():
            nom = ctx.ID().getText()
            if nom in self.variables:
                self.pila.append(self.variables[nom])
            elif nom in self.funcions:
                self.executaFuncio(nom)
            else:
                raise Exception("La funció/variable no està definida")
            

    def visitOpBinari(self, ctx:gParser.OpBinariContext):
        operador = ctx.getText()
        if operador == '+':
            return lambda a, b: a + b
        elif operador == '-':
            return lambda a, b: a - b
        elif operador == '*':
            return lambda a, b: a * b
        elif operador == '%':
            return lambda a, b: (_ for _ in ()).throw(Exception("Error: divisió entre zero")) if np.any(b == 0) else a // b
        elif operador == '|':
            return lambda a, b: b % a
        elif operador == '^':
            return lambda a, b: a ** b
        elif operador == '>':
            return lambda a, b: (a > b).astype(int)
        elif operador == '<':
            return lambda a, b: (a < b).astype(int)
        elif operador == '>=':
            return lambda a, b: (a >= b).astype(int)
        elif operador == '<=':
            return lambda a, b: (a <= b).astype(int)
        elif operador == '=':
            return lambda a, b: (a == b).astype(int)
        elif operador == '<>':
            return lambda a, b: (a != b).astype(int)
        elif operador == ',':
            return lambda a, b: np.concatenate([a, b])
        elif operador == '#':
            return lambda a, b=None: np.size(a) if b is None else np.array(b)[np.array(a, dtype=bool)]
        elif operador == '{':
            return lambda indices, array: (
                array[indices] if isinstance(indices, np.ndarray) 
                else array[np.array([indices]) if isinstance(array, np.ndarray)
                else np.array([array])[indices]]
            )


    def visitOpUnari(self, ctx:gParser.OpUnariContext):
        operador = ctx.getText()        
        if operador == ']':
            return lambda a: a
        elif operador == '#':
            return lambda a, b=None: np.size(a) if b is None else np.array(b)[np.array(a, dtype=bool)]
        elif operador == 'i.':
            return lambda a: np.arange(int(a.item()) if isinstance(a, np.ndarray) else int(a))
        

    def visitAdverbi(self, ctx:gParser.AdverbiContext):
        return self.visitChildren(ctx)

    
def main():
    if len(sys.argv) != 2:
        print("Error d'us: python3 g.py <programa.j>")
        sys.exit(1)

    filename = sys.argv[1]
    if not filename.endswith('.j'):
        print("Error: El fitxer ha de tenir l'extensió .j")
        sys.exit(1)

    try:
        with open(filename, 'r') as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: No s'ha trobat el fitxer {filename}.")
        sys.exit(1)

    visitor = EvalVisitor()
    for line in lines:
        stripped = line.strip()
        if not stripped or stripped.startswith('NB.'):
            continue

        try:
            input_stream = InputStream(stripped)
            lexer = gLexer(input_stream)

            error_listener = SyntaxErrorListener()
            lexer.removeErrorListeners()
            lexer.addErrorListener(error_listener)

            token_stream = CommonTokenStream(lexer)
            parser = gParser(token_stream)
            parser.removeErrorListeners()
            parser.addErrorListener(error_listener)

            tree = parser.root()
            if parser.getNumberOfSyntaxErrors() > 0:
                print(f"S'ha trobat un error sintàctic en: {stripped}")
                continue

            visitor.visit(tree)

        except Exception as e:
            print(f"S'ha trobat un error: {e}")

if __name__ == '__main__':
    main()


