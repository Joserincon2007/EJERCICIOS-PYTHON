n_estados = int(input("¿Cuántos estados procesará?: "))

for e in range(n_estados):
    cod_est = int(input("\nCódigo del Estado (2 dígitos): "))
    nom_est = input("Nombre del Estado: ")
    n_ciudades = int(input(f"¿Cuántas ciudades hay en {nom_est}?: "))
    
    neto_estado = 0
    ciudades_no_meta = 0
    ciudades_rango_especial = 0 

    for c in range(n_ciudades):
        cod_ciu = int(input(f"  Código Ciudad (3 dígitos, termina en {cod_est}): "))
        nom_ciu = input("  Nombre de la Ciudad: ")
        meta_ciu = int(input("  Unidades de venta esperada: "))
        n_canales = int(input("  ¿Cuántos canales de comercialización hay?: "))
        
        total_u_ciu = 0
        total_bruto_ciu = 0
        comision_tienda_ciu = 0
        comision_calle_ciu = 0
        max_neto_canal = -1
        cod_canal_top = 0
        min_u_vendedor = 1e99
        cod_vendedor_min = 0

        for ca in range(n_canales):
            cod_canal = int(input("    Código del Canal (4 dígitos): "))
            n_vendedores = int(input("    ¿Cuántos vendedores tiene este canal?: "))
            neto_canal = 0

            for v in range(n_vendedores):
                cod_vend = int(input("      Código Vendedor (5 dígitos): "))
                u_vend = int(input("      Unidades vendidas: "))
                monto_vend = float(input("      Monto total vendido: "))
                
             
                tipo = cod_vend // 1000
                if tipo == 11: 
                    
                    cometa = monto_vend * 0.10
                    comision_tienda_ciu += cometa
                else: 
                    cometa = monto_vend * 0.15
                    comision_calle_ciu += cometa
                
                neto_vendedor = monto_vend - cometa
                neto_canal += neto_vendedor
   
                total_u_ciu += u_vend
                total_bruto_ciu += monto_vend
                
                if u_vend < min_u_vendedor:
                    min_u_vendedor = u_vend
                    cod_vendedor_min = cod_vend

            if neto_canal > max_neto_canal:
                max_neto_canal = neto_canal
                cod_canal_top = cod_canal

        print(f"\n    >> REPORTE CIUDAD {cod_ciu} ({nom_ciu})")
        print(f"    Unidades: {total_u_ciu} | Bruto: ${total_bruto_ciu}")
        print(f"    Comisión Tienda: ${comision_tienda_ciu} | Calle: ${comision_calle_ciu}")
        print(f"    Mejor Canal: {cod_canal_top} | Vendedor Menos Ventas: {cod_vendedor_min}")

        neto_ciudad = total_bruto_ciu - (comision_tienda_ciu + comision_calle_ciu)
        neto_estado += neto_ciudad
        
        if total_u_ciu < meta_ciu:
            ciudades_no_meta += 1

        if (meta_ciu * 1.4) <= total_u_ciu <= (meta_ciu * 1.6):
            ciudades_rango_especial += 1

    print(f"\n--- REPORTE ESTADO {cod_est} ({nom_est}) ---")
    print(f"Monto Neto Total: ${neto_estado}")
    print(f"Ciudades que no alcanzaron meta: {(ciudades_no_meta/n_ciudades)*100}%")
    print(f"Ciudades 40%-60% sobre meta: {ciudades_rango_especial}")