NB. Prova per veure que les operacions funcinen bé

NB. Operacions bàsiques
1 + 1 - 1 - 1 + 1 - 1 * 1    NB. RESULTAT: 2

((5 + 5) * (5 - 5) + 1) * 3  NB. RESULTAT: 30

1 + _1 _2 _3 _4 _5           NB. RESULTAT: 0 _1 _2 _3 _4

10 0 - 5 5                   NB. RESULTAT: 5 _5

3 * 0 1 2                    NB. RESULTAT: 0 3 6

9 % 3 1 2                    NB. RESULTAT: 3 9 4

2 | 9 8 7                    NB. RESULTAT: 1 0 1

3 ^ 0 1 2                    NB. RESULTAT: 1 3 9

2 3 4 > 1 3 5                NB. RESULTAT: 1 0 0

5 <= 5 6 4                   NB. RESULTAT: 1 1 0

1 2 3 <> 3 2 1               NB. RESULTAT: 1 0 1

2 = 2                        NB. RESULTAT: 1

NB. Operacions combinades 
+ / 1 + i. 10                NB. RESULTAT: 55

2 ^ ~  3                      NB. RESULTAT: 9

*: i. 4                      NB. RESULTAT: 0 1 4 9

i. 0                         NB. RESULTAT: res

0 1 2 3 , 0 1 2              NB. RESULTAT: 0 1 2 3 0 1 2

4 , 0 1 2                    NB. RESULTAT: 4 0 1 2

(i. 4) , 0 1 2               NB. RESULTAT: 0 1 2 3 0 1 2

(i. 4) , (i. 3)              NB. RESULTAT: 0 1 2 3 0 1 2

(i. 4) , ~ (i. 3)            NB. RESULTAT: 0 1 2 0 1 2 3 

(i. 4) # ~ 0 1 0 1           NB. RESULTAT: 1 3  

0 1 0 1 # i. 4               NB. RESULTAT: 1 3 

0 2 { i. 5                   NB. RESULTAT: 0 2

# 1 0 1 0 1 # i. 5           NB. RESULTAT: 3

(0 2 { i. 5) , (1 3 { i. 5)  NB. RESULTAT: 0 2 1 3

1 0 1 0 0 # (i. 4) , 4       NB. RESULTAT: 0 2

+: *: i. 6                   NB. RESULTAT: 0 2 8 18 32 50

+/ +: *: i. 6                NB. RESULTAT: 110 