from sympy import symbols , I , solve , im ,re , Abs
# declaration de z
z = symbols('z')
equation = z**3 - (4 - 11*I)*z**2 - (22 + 30*I)*z + 68 + 54*I
print("resolution de l'equation")
# 1 verification 
eq = equation.subs(z , 2 + I).simplify() == 0
print("z = 2 + i est solution :", eq)
# 2 resolution de l'equation
solution = solve(equation , z)
print("les 3 solutions sont : ", solution)
# 3 Identification
solution_id = sorted( solution, key=lambda sol : im(sol))
z_c = solution_id[0]
z_b = solution_id[1]
z_a = solution_id[2]
print(f"affixe \n z_A = {z_a}\n z_B = {z_b}\n z_C = {z_c}")
print("Geometrie")
#4 calcul affixe D
z_d = 2 * z_c - z_b
print("affixe D = :", z_d)
# 5 calcul de la distance
AB = Abs(z_b - z_a)
BC = Abs(z_c - z_b)
AC = Abs(z_c - z_a)
rectangle = (AB**2 + BC**2 == AC**2)
print(f"distance : AB = {AB}, BC = {BC}, AC = {AC}")
print("le triangle est rectangle en B: ", rectangle)
# 6 calcul de l'air
air_ABC= (AB * BC) / 2
air_ABCD = 2 * air_ABC
print("l'air du quadrilatere est :", round(float(air_ABCD ), 2))

# Revise le jour3 .
