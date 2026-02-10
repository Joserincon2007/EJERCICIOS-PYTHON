total_encuestados = 0

suma_edad_mujeres = 0
cant_mujeres = 0
suma_edad_hombres = 0
cant_hombres = 0

solteros = 0
casados = 0
otros_estados = 0
hombres_solteros = 0
mujeres_solteras = 0

especialidades = {}

mujeres_adultas = 0 
hombres_jovenes = 0  

continuar = "s"

while continuar.lower() == "s":
    print(f"\n--- Registro del Alumno {total_encuestados + 1} ---")
    
    edad = int(input("Edad: "))
    sexo = input("Sexo (M/F): ").upper()
    estado_civil = input("Estado Civil (S: Soltero, C: Casado, O: Otro): ").upper()
    especialidad = input("Especialidad: ").strip().capitalize()

    total_encuestados += 1

    if sexo == "F":
        cant_mujeres += 1
        suma_edad_mujeres += edad
        if edad > 21:
            mujeres_adultas += 1
        if estado_civil == "S":
            mujeres_solteras += 1
    else:
        cant_hombres += 1
        suma_edad_hombres += edad
        if 17 < edad < 21:
            hombres_jovenes += 1
        if estado_civil == "S":
            hombres_solteros += 1

    if estado_civil == "S": solteros += 1
    elif estado_civil == "C": casados += 1
    else: otros_estados += 1

    if especialidad in especialidades:
        especialidades[especialidad] += 1
    else:
        especialidades[especialidad] = 1

    continuar = input("¿Desea ingresar otro alumno? (s/n): ")

print("\n" + "="*30)
print("ESTADÍSTICAS FINALES")
print("="*30)

if total_encuestados > 0:

    prom_f = suma_edad_mujeres / cant_mujeres if cant_mujeres > 0 else 0
    prom_m = suma_edad_hombres / cant_hombres if cant_hombres > 0 else 0
    print(f"a. Promedio edad mujeres: {prom_f:.2f}")
    print(f"b. Promedio edad hombres: {prom_m:.2f}")

    print(f"c. Total Mujeres: {cant_mujeres} | Total Hombres: {cant_hombres}")

    print(f"d. Porcentajes Estado Civil:")
    print(f"   - Solteros: {(solteros/total_encuestados)*100:.1f}%")
    print(f"   - Casados: {(casados/total_encuestados)*100:.1f}%")
    print(f"   - Otros: {(otros_estados/total_encuestados)*100:.1f}%")

    print("e. Especialidades:")
    for esp, cant in especialidades.items():
        porc = (cant / total_encuestados) * 100
        print(f"   - {esp}: {cant} alumno(s) ({porc:.1f}%)")

    porc_muj_adv = (mujeres_adultas / total_encuestados) * 100
    porc_hom_jov = (hombres_jovenes / total_encuestados) * 100
    print(f"f. Porcentaje mujeres adultas (>21): {porc_muj_adv:.1f}%")
    print(f"g. Porcentaje hombres jóvenes (18-20): {porc_hom_jov:.1f}%")

    print(f"h. Hombres solteros: {hombres_solteros} | Mujeres solteras: {mujeres_solteras}")

else:
    print("No se ingresaron datos.")