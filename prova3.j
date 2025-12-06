NB. Prova per veure que les funcions i les variables funcionen bé

y =: 4 5 6
2 * y                                           NB. resultat: 8 10 12

a =: 10 20 30
a - 5                                           NB. resultat: 5 15 25

double =: 2 * ]
doubleSum =: +/ @: double @: i.
doubleSum 5                                     NB. resultat: 20

oddIndexMask =: (i. 6) #~ 0 1 0 1 0 1 
oddIndexMask                                    NB. resultat: 1 3 5
oddValues =: oddIndexMask { 10 20 30 40 50 60
oddValues                                       NB. resultat: 20 40 60

gt0 =: (0 1 1 1 1 1) # ]
gt0 i. 6     
sum1 =: i. @: 1 + ]                             NB. resultat: 1 2 3 4
fact =: */ @: gt0 @: sum1
fact 5                                          NB. resultat: 120

mod3 =: 3 | ]
eq0 =: 0 = ]
multiple3 =: eq0 @: mod3
(multiple3 i. 10) # i.10                        NB. resultat: 0 3 6 9

inc =: 1 + ]
applyTwice =: inc @: inc
applyTwice 5                                    NB. resultat: 7

gt10 =: 10 < ]
countGt10 =: +/ @: gt10
countGt10 5 15 25 1 2 3                         NB. resultat: 2

