total = masc = fem = tachira = d_capital = 0
grupos = {"G1": 0, "G2": 0, "G3": 0, "G4": 0}

while input("\n¿Registrar niño? (s/n): ").lower() == 's':
    sexo = input("Sexo (M/F): ").upper()
    edad = int(input("Edad: "))
    estado = input("Estado (Tachira/Distrito Capital/Otro): ").strip().title()
    total += 1

    if estado == "Tachira": tachira += 1
    elif estado == "Distrito Capital": d_capital += 1

    if edad < 1: grupos["G1"] += 1
    elif 1 <= edad <= 3: grupos["G2"] += 1
    elif 4 <= edad <= 6: grupos["G3"] += 1
    else: grupos["G4"] += 1

    if sexo == "M": masc += 1
    else: fem += 1

if total > 0:
    print(f"\n--- ESTADÍSTICAS UNICEF ---")
    print(f"a. Tachira: {(tachira/total)*100:.1f}% | Dtto. Capital: {(d_capital/total)*100:.1f}%")
    print(f"b. Grupos: <1 año: {grupos['G1']}, 1-3: {grupos['G2']}, 4-6: {grupos['G3']}, >6: {grupos['G4']}")
    print(f"c. Niños: {masc} ({(masc/total)*100:.1f}%) | Niñas: {fem} ({(fem/total)*100:.1f}%)")
else:
    print("No hay datos registrados.")