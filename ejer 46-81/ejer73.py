print("--- Datos de Fecha de Corte ---")
dia_c, mes_c, año_c = int(input("Día: ")), int(input("Mes: ")), int(input("Año: "))

total_nacional = 0
max_agencia_nacional = 0
cant_agencias_nacional = 0

num_estados = int(input("Cantidad de estados: "))
for e in range(num_estados):
    cod_est = input("Código de Estado: ")
    deuda_estado = 0
    max_deuda_ag = 0; min_deuda_ag = 1e99
    cod_max_ag = ""; cod_min_ag = ""

    num_agencias = int(input(f"Cantidad de agencias en {cod_est}: "))
    for a in range(num_agencias):
        cod_ag = input("Código de Agencia: ")
        clientes_agencia = 0
        deuda_agencia = 0
        max_deuda_cliente = 0
        cod_cliente_top = ""

        num_clientes = int(input(f"Clientes en agencia {cod_ag}: "))
        for c in range(num_clientes):
            cod_cli = input("Código Cliente: ")
            nom = input("Nombre: ")
            dir_c = input("Dirección: ")
            
            p_pendientes = 0
            monto_cli = 0
            
            print(f"\nRECIBO: {nom} ({cod_cli}) | Dir: {dir_c} | Est: {cod_est} | Ag: {cod_ag}")
            
            num_pagares = int(input(f"¿Cuántos pagarés tiene {nom}?: "))
            for p in range(num_pagares):
                num_p = input("Num Pagaré: ")
                dv, mv, av = int(input("Día vto: ")), int(input("Mes vto: ")), int(input("Año vto: "))
                monto = float(input("Monto: "))
                
                if av < año_c or (av == año_c and mv < mes_c) or (av == año_c and mv == mes_c and dv <= dia_c):
                    print(f" - Pagaré {num_p} | Vence: {dv}/{mv}/{av} | $: {monto}")
                    monto_cli += monto
                    p_pendientes += 1
            
            print(f"TOTAL CLIENTE: {monto_cli} | Cantidad: {p_pendientes}\n")

            if p_pendientes > 0:
                clientes_agencia += 1
                deuda_agencia += monto_cli
                if monto_cli > max_deuda_cliente:
                    max_deuda_cliente = monto_cli
                    cod_cliente_top = cod_cli

        print(f"--- INFO AGENCIA {cod_ag} ---")
        print(f"Clientes con deuda: {clientes_agencia} | Total: {deuda_agencia} | Top Cliente: {cod_cliente_top}")
        
        deuda_estado += deuda_agencia
        if deuda_agencia > max_deuda_ag:
            max_deuda_ag = deuda_agencia
            cod_max_ag = cod_ag
        if deuda_agencia < min_deuda_ag:
            min_deuda_ag = deuda_agencia
            cod_min_ag = cod_ag
        
        total_nacional += deuda_agencia
        if deuda_agencia > max_agencia_nacional: max_agencia_nacional = deuda_agencia
        cant_agencias_nacional += 1


print(f"--- INFO ESTADO {cod_est} ---")
print(f"Total deuda: {deuda_estado} | Ag. Mayor: {cod_max_ag} | Ag. Menor: {cod_min_ag}")

print(f"\n--- NACIONAL ---")
print(f"Promedio de montos máximos por agencia: {total_nacional / cant_agencias_nacional}")