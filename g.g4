grammar g;
root : statement* EOF ;

statement
    : ID '=:' funcio        #assignacioFuncio
    | ID '=:' expressio     #assignacioVariable
    | expressio             #expressions
    ;

funcio
    : operadorU                            #opSimple 
    | expressio operadorB ']'              #opIdentitat
    | funcio '@:' funcio                   #composicio
    ;

expressio
    : '(' expressio ')'                             #agrupacio
    | <assoc=right> expressio operadorB expressio   #operacioBinaria
    | operadorU expressio                           #operacioUnaria
    | llista                                        #esLlista
    | ID                                            #identificador
    ;

llista : NUM+ ;

operadorU 
    : opUnari 
    | (opBinari adverbi) 
    | ID
    ;

operadorB : opBinari | (opBinari '~');

opBinari : '+' | '-' | '*' | '%' | '|' | '^' | '>' | '<' | '>=' | '<=' | '=' | '<>' 
   | ',' | '#' | '{' ;

opUnari : ']' | 'i.' | '#';

adverbi : ':' | '/' ;

ID : [a-zA-Z][a-zA-Z0-9_]* ;
NUM : '_'? [0-9]+ ;
WS : [ \t\n\r]+ -> skip ; 
COMENTARI: 'NB.' ~[\r\n]* -> skip ;
LEXICAL_ERROR : . ;