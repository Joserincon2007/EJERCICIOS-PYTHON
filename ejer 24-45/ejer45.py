a = float(input("A: "))
b = float(input("B: "))
c = float(input("C: "))

d = (b**2) - (4 * a * c)

if d == 0:
    x = -b / (2 * a)
    print(f"X1 = X2 = {x}")
elif d > 0:
    x1 = (-b + d**0.5) / (2 * a)
    x2 = (-b - d**0.5) / (2 * a)
    print(f"X1 = {x1}, X2 = {x2}")
else:
    print("No tiene solución en los Reales")