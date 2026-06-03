from math import comb
#definition de la loi hypergeometrique
N = 200
n = 3
print(" Analyse de l'insertion")
# 1 Calcule la probabilite que les 3 certifies choisis aient tous trouve un emploi dans les 3 mois
K1 = 120
P1 = (comb(K1 , 3)* comb(N - K1, n - 3))/ comb(N , n)
print(f"P(X = 3) = {P1: .4f}")
# 2 Calcule la probabilite qu’exactement 1 des 3 certifies n’ait pas encore trouve d’emploi
K2 = 30
P2 = (comb(K2 , 1)* comb(N - K2,n - 1))/ comb(N , n)
print(f"probabilité (1 sans emploi) = {P2: .4f} ")
# 3 Calcule l’esperance E(X) et la variance V (X).
esperance_X = n * (K1 /N) 
variance_X = n * (K1 /N) * (1 - K1 / N) *((N - n)/(N - 1))
print(f" Esperance E(X) = {esperance_X: .1f} | Variance V(X) ={variance_X:.4f} ")
# 4 Calcule la probabilite que X ≥ 2.
px_2 = (comb(K1 , 2)* comb(N - K1, n - 2))/ comb(N ,n)
p4 = px_2 + P1
print(f"P(X ≥ 2 ) = {p4:.4f}")