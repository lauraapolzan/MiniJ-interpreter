NB. Prova per veure que les funcions de l'enunciat funcionen

NB. Operacions bàsiques
1 1 1 + 1 2 3        NB. Esperat: 2 3 4
1 + 1 2 3            NB. Esperat: 2 3 4
1 1 + 1 2 3          NB. Esperat: length error
5 + 2 * 3            NB. Esperat: 11
5 * 2 + 3            NB. Esperat: 25
(5 * 2) + 3          NB. Esperat: 13
_1 * 2 3             NB. Esperat: _2 _3

NB. Operadors
5 - 2               NB. Esperat: 3
2 * 3               NB. Esperat: 6
6 % 2               NB. Esperat: 3
2 | 7               NB. Esperat: 1
2 ^ 3               NB. Esperat: 8

NB. Operadors relacionals
1 > 0               NB. Esperat: 1
2 < 1               NB. Esperat: 0
2 >= 2              NB. Esperat: 1
1 <= 0              NB. Esperat: 0
3 = 3               NB. Esperat: 1
3 <> 4              NB. Esperat: 1

NB. Identitat i concatenació
] 1                 NB. Esperat: 1
1 , 2 3             NB. Esperat: 1 2 3

NB. Mida i filtre
# 1 2               NB. Esperat: 2
1 0 1 0 # 1 2 3 4   NB. Esperat: 1 3

NB. Accés per índex
0 2 { 2 3 4         NB. Esperat: 2 4

NB. Vector naturals
i. 4                NB. Esperat: 0 1 2 3

NB. Adverbi ':'
+: 1 2 3            NB. Esperat: 2 4 6

NB. Adverbi '/'
+/ 1 2 3            NB. Esperat: 6

NB. Flip
7 |~ 2              NB. Esperat: 1

NB. Variables
x =: 1 2 3
1 + x               NB. Esperat: 2 3 4

NB. Funcions
square =: *:
square 1 2 3 4      NB. Esperat: 1 4 9 16

NB. Composició
mod2 =: 2 | ]
eq0 =: 0 = ]
parell =: eq0 @: mod2
parell i. 6         NB. Esperat: 1 0 1 0 1 0

NB. Funció composta alternativa
parell =: 0 = ] @: 2 | ]
parell i. 6         NB. Esperat: 1 0 1 0 1 0

NB. Més funcions amb composició i fold
inc =: 1 + ]
test =: +/ @: inc @: i.
test 3              NB. Esperat: 6