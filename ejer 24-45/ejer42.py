edad_meses = float(input("Edad en meses: "))
sexo = input("Sexo (H/M): ").upper()
hemo = float(input("Nivel de hemoglobina: "))

if edad_meses <= 1:
    minimo = 13
elif edad_meses <= 6:
    minimo = 10
elif edad_meses <= 12:
    minimo = 11
elif edad_meses <= 60: 
    minimo = 11.5
elif edad_meses <= 120: 
    minimo = 12.6
elif edad_meses <= 180: 
    minimo = 13
elif sexo == "M": 
    minimo = 12
else: 
    minimo = 14
if hemo < minimo:
    print("Resultado: Positivo para Anemia")
else:
    print("Resultado: Negativo")