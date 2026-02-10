total_pasajeros = 0
sin_pago = 0

while input("\n¿Procesar nuevo vuelo? (s/n): ").lower() == 's':
    n_vuelo = input("Número de vuelo: ")
    monto_vuelo = 0
    pasajero_max = {"nombre": "", "peso": -1, "cod": ""}
    pasajero_min = {"nombre": "", "peso": float('inf'), "cod": ""}

    while input(f"¿Agregar pasajero al vuelo {n_vuelo}? (s/n): ").lower() == 's':
        nombre = input("Nombre: ")
        cod_abordo = input("Código de abordo: ")
        n_maletas = int(input("Cant. maletas: "))
        
        peso_total_pas = 0
        monto_pas = 0
        maleta_top = {"id": "", "peso": -1}

        for i in range(n_maletas):
            cod_m = input(f"  ID maleta {i+1}: ")
            p = float(input(f"  Peso (kg) maleta {i+1}: "))
            
            if p > maleta_top["peso"]:
                maleta_top = {"id": cod_m, "peso": p}

            if p <= 3: t = 0
            elif p <= 6: t = 600
            elif p <= 9: t = 1200
            elif p <= 12: t = 1500
            elif p <= 15: t = 2000
            else: t = 2500
            
            monto_pas += (p * t)
            peso_total_pas += p

        total_pasajeros += 1
        if monto_pas == 0: sin_pago += 1
        monto_vuelo += monto_pas

        if peso_total_pas > pasajero_max["peso"]:
            pasajero_max = {"nombre": nombre, "peso": peso_total_pas, "cod": cod_abordo}
        if peso_total_pas < pasajero_min["peso"]:
            pasajero_min = {"nombre": nombre, "peso": peso_total_pas, "cod": cod_abordo}

        print(f"\n>> {nombre} (Vuelo: {n_vuelo}): {peso_total_pas}kg | Total: ${monto_pas:,.2f}")
        print(f">> Maleta más pesada: {maleta_top['id']} ({maleta_top['peso']}kg)")

    print(f"\n--- RESUMEN VUELO {n_vuelo} ---")
    print(f"Monto Total: ${monto_vuelo:,.2f}")
    print(f"Más pesado: {pasajero_max['nombre']} ({pasajero_max['peso']}kg)")
    print(f"Menos pesado: {pasajero_min['nombre']} ({pasajero_min['peso']}kg)")

if total_pasajeros > 0:
    porc = (sin_pago / total_pasajeros) * 100
    print(f"\nRESULTADO DÍA: {porc:.1f}% de los pasajeros no pagaron equipaje.")