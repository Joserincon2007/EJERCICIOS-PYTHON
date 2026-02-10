M = int(input("Cuantos empleados: "))
v1 = 0
v2 = 0
v3 = 0
ext_impar = 0
suma_edades = 0
pago_total = 0

for i in range(M):
    nombre = input("Nombre: ")
    nacionalidad = input("V o E: ")
    edad = int(input("Edad: "))
    tipo = int(input("Tipo (1, 2 o 3): "))
    horas = int(input("Horas trabajadas: "))

    if tipo == 1:
        pago = 5000
    if tipo == 2:
        pago = 10000
    if tipo == 3:
        pago = 15000

    sueldo = horas * pago
    seguro = 0
    if sueldo > 100000:
        seguro = sueldo * 0.03
    
    sueldo_final = sueldo - seguro

    if nacionalidad == "V":
        if tipo == 1: v1 = v1 + 1
        if tipo == 2: v2 = v2 + 1
        if tipo == 3: v3 = v3 + 1

    if nacionalidad == "E":
        if edad % 2 != 0:
            ext_impar = ext_impar + 1
    
    suma_edades = suma_edades + edad
    pago_total = pago_total + sueldo_final

print("Venezolanos Tipo 1:", v1)
print("Venezolanos Tipo 2:", v2)
print("Venezolanos Tipo 3:", v3)
print("Extranjeros edad impar:", ext_impar)
print("Promedio de edad:", suma_edades / M)
print("Total a pagar:", pago_total)