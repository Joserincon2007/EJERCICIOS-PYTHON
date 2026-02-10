distancia = float(input("ingresa la distancia recorrida en km:"))

if distancia <= 300:
    total_pagar = 5000

elif distancia <= 1000:
    km_extra = distancia - 300
    total_pagar = 5000 +(km_extra*200)

else:
    base= 5000
    tramo_intermedio = 140000
    excedente_1000= distancia - 1000
    total_pagar = base + tramo_intermedio + (excedente_1000 * 150)

print("El cliente debe pagar:", total_pagar, "Bolívares")
