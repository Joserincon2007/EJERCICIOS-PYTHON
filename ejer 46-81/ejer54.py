n = 64
nt = 23

promedios = []

for i in range(n):
    print(f"\nCuestionario {i+1}")
    total = 0
    for j in range(nt):
        valor = int(input(f"Pregunta {j+1} (1-5): "))
        total += valor
    promedio = total / nt
    promedios.append(promedio)

prom_general = sum(promedios) / n

mayor = max(promedios)
menor = min(promedios)

pos_mayor = promedios.index(mayor) + 1
pos_menor = promedios.index(menor) + 1

menor_3 = sum(1 for x in promedios if x < 3)
mayor_4 = sum(1 for x in promedios if x > 4)
entre_45_5 = sum(1 for x in promedios if 4.5 <= x <= 5)

print("\nRESULTADOS")
print("Promedio general:", round(prom_general,2))
print("Mayor promedio:", mayor, "Cuestionario:", pos_mayor)
print("Menor promedio:", menor, "Cuestionario:", pos_menor)
print("Porcentaje <3 respecto >4:", round((menor_3 / mayor_4)*100,2) if mayor_4>0 else 0,"%")
print("Porcentaje entre 4.5 y 5:", round((entre_45_5/n)*100,2),"%")