n = int(input("Cantidad de empresas: "))

agricolas = 0
mineras_sur = 0
mineras_total = 0

trab = {"A":[], "M":[], "I":[]}
local_i = {"N":0,"S":0,"C":0}

for i in range(n):
    act = input("Actividad (A/M/I): ").upper()
    loc = input("Localización (N/S/C): ").upper()
    t = int(input("Trabajadores: "))

    if act == "A":
        agricolas += 1

    if act == "M":
        mineras_total += 1
        if loc == "S":
            mineras_sur += 1

    trab[act].append(t)

    if act == "I":
        local_i[loc] += 1

print("\nRESULTADOS")
print("Porcentaje agrícolas:", round((agricolas/n)*100,2),"%")
print("Porcentaje mineras sur:", round((mineras_sur/mineras_total)*100,2) if mineras_total>0 else 0,"%")

for k in trab:
    if trab[k]:
        print(f"Promedio trabajadores {k}:", sum(trab[k])/len(trab[k]))

print("Localización con más industrias:", max(local_i, key=local_i.get))