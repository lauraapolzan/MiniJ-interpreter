# Variables
GRAMMAR=g.g4
ANTLR4=antlr4  
LEXER=gLexer.py
PARSER=gParser.py
VISITOR=gVisitor.py
FILES=$(LEXER) $(PARSER) $(VISITOR) 
OUTPUT=g.py 
INPUT=input.txt  

all: $(FILES)

$(FILES): $(GRAMMAR)
	$(ANTLR4) -Dlanguage=Python3 -no-listener -visitor $(GRAMMAR)

run: $(FILES)
	python3 $(OUTPUT) $(INPUT)

clean:
	rm -f $(LEXER) $(PARSER) $(VISITOR) __init__.py g.tokens gLexer.tokens gLexer.interp g.interp

rebuild: clean all

run_input: $(FILES)
	python3 $(OUTPUT) $(input)
