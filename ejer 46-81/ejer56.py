a = int(input("Dividendo: "))
b = int(input("Divisor: "))

cociente = 0

while a >= b:
    a -= b
    cociente += 1

print("Cociente:", cociente)
print("Resto:", a)
