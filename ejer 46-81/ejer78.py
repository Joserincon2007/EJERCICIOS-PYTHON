PVP1, PVP2, PVP3 = 100, 200, 300 
n_sucursales = int(input("¿Cuántas sucursales reportan?: "))
sucursales_cumplieron = 0

for s in range(n_sucursales):
    cod_suc = int(input("\nCódigo Sucursal (2 dígitos): "))
    desc_suc = input("Descripción de la sucursal: ")
    esperado = float(input("Monto de venta esperado: "))
    n_puntos = int(input(f"¿Cuántos puntos de venta tiene la sucursal {cod_suc}?: "))
    
    total_sucursal = 0
    max_comision = -1
    punto_mas_comision = 0

    for p in range(n_puntos):
        cod_punto = int(input(f"  Código Punto de Venta (4 dígitos): "))
        u1 = int(input("    Unidades Producto 1: "))
        u2 = int(input("    Unidades Producto 2: "))
        u3 = int(input("    Unidades Producto 3: "))
        
        total_unidades = u1 + u2 + u3
        monto_bruto = (u1 * PVP1) + (u2 * PVP2) + (u3 * PVP3)
        comision = monto_bruto * 0.10
        monto_neto = monto_bruto - comision
        menor_u = u1
        cod_menor = 1
        if u2 < menor_u:
            menor_u = u2
            cod_menor = 2
        if u3 < menor_u:
            cod_menor = 3
        print(f"    - Punto: {cod_punto} | Unidades: {total_unidades} | Neto: ${monto_neto}")
        print(f"    - Comisión: ${comision} | Producto menos vendido: {cod_menor}")
        total_sucursal += monto_bruto
        if comision > max_comision:
            max_comision = comision
            punto_mas_comision = cod_punto
    porcentaje_suc = (total_sucursal / esperado) * 100
    if total_sucursal >= esperado:
        sucursales_cumplieron += 1

    print(f"\n--- REPORTE SUCURSAL {cod_suc} ({desc_suc}) ---")
    print(f"Total Vendido: ${total_sucursal}")
    print(f"Meta Alcanzada: {porcentaje_suc:.2f}%")
    print(f"Punto con más comisión: {punto_mas_comision} (${max_comision})")

print(f"\nPorcentaje de sucursales que cumplieron la meta: {(sucursales_cumplieron / n_sucursales) * 100}%")