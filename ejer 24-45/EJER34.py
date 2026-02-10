categoria = int(input("ingrese la categoria del trabajador:"))
sueldo_actual = float(input("ingrese su sueldo actual:"))

if categoria == 1:
    porcentaje = 0.15
elif categoria == 2:
    porcentaje = 0.10
elif categoria == 3:
    porcentaje = 0.08
elif categoria == 4:
    porcentaje = 0.07
else:
    porcentaje = 0
    print("categoria no valida")

aumento = sueldo_actual * porcentaje
nuevo_sueldo = sueldo_actual + aumento

print(" el aumento es de:", aumento)
print("el nuevo sueldo es:", nuevo_sueldo)