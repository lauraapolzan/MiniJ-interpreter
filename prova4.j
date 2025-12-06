NB. Prova per comprovar la detecció d'errors

NB. Error: funció no definida
noExisteix 3                 NB. ERROR esperat: La funció/variable no està definida

NB. Error: divisió entre zero
10 % 0                       NB. ERROR esperat: Error: divisió entre zero

NB. Error: operació amb llistes de longitud incompatible
1 2 3 + 4 5                  NB. ERROR esperat: length error

NB. Error: índex fora de rang
5 { 1 2 3                    NB. ERROR esperat: índex fora de rang

NB. Error: ús incorrecte de símbols
(1 + ) 2                    NB. ERROR esperat: error de sintaxi

NB. Error: assignació amb operador invàlid
x := 3                      NB. ERROR esperat: error de sintaxi (operador ':=' no vàlid)

NB. Error: composició amb operand invàlid
double =: + @: 5            NB. ERROR esperat: error de composició (funció no vàlida)

NB. Error: aplicació de funció no callable
a =: 3
a 4                         NB. ERROR esperat: 'a' no és una funció


3 + * 4                     NB. Error sintàctic: falta un element esperat

(+ 1 2                      NB. Error sintàctic: falta un element esperat