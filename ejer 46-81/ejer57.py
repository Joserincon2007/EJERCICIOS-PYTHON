n = float(input("Número positivo: "))

x = 0.1

while True:
    rn = (x + n/x) / 2
    if abs(x - rn) < 0.000001:
        break
    x = rn

print("Raíz aproximada:", rn)