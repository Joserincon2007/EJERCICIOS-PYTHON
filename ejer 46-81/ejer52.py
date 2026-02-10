suma_niños = 0
cantidad_niños = 0
suma_jóvenes = 0
cantidad_jóvenes = 0
suma_adultos = 0
cantidad_adultos = 0
suma_viejos = 0
cantidad_viejos = 0


for i in range(1, 101):
    print("Persona", i)
    edad = int(input("Ingrese la edad: "))
    peso = float(input("Ingrese el peso (kg): "))

    if edad <= 12:
        suma_niños += peso
        cantidad_niños += 1
    elif edad <= 29:
        suma_jóvenes += peso
        cantidad_jóvenes += 1
    elif edad <= 59:
        suma_adultos += peso
        cantidad_adultos += 1
    else:  
        suma_viejos += peso
        cantidad_viejos += 1


promedio_niños = suma_niños / cantidad_niños if cantidad_niños > 0 else 0
promedio_jóvenes = suma_jóvenes / cantidad_jóvenes if cantidad_jóvenes > 0 else 0
promedio_adultos = suma_adultos / cantidad_adultos if cantidad_adultos > 0 else 0
promedio_viejos = suma_viejos / cantidad_viejos if cantidad_viejos > 0 else 0


print("Promedios de peso por categoría:")
print("Niños:", promedio_niños)
print("Jóvenes:", promedio_jóvenes)
print("Adultos:", promedio_adultos)
print("Viejos:", promedio_viejos)
