a = int(input("Multiplicador: "))
b = int(input("Multiplicando: "))

suma = 0

while a >= 1:
    if a % 2 != 0:
        suma += b
    a //= 2
    b *= 2

print("Resultado:", suma)