n_obreros = int(input("¿Cuántos obreros hay?: "))
meta = int(input("Meta de producción semanal (unidades): "))

alcanzaron_meta = 0
total_bloquera = 0
max_produccion = 0
nombre_max = ""

for i in range(n_obreros):
    nombre = input(f"\nNombre del obrero {i+1}: ")
    suma_semanal = 0
    
    for dia in range(1, 7):
        producido_dia = int(input(f"Producción día {dia}: "))
        suma_semanal += producido_dia
    
    porcentaje_meta = (suma_semanal / meta) * 100
    print(f"Obrero: {nombre}")
    print(f"Total semanal: {suma_semanal}")
    print(f"Cumplimiento: {porcentaje_meta}%")
    
    total_bloquera += suma_semanal
    
    if suma_semanal >= meta:
        alcanzaron_meta += 1
        
    if suma_semanal > max_produccion:
        max_produccion = suma_semanal
        nombre_max = nombre
print("\n" + "="*20)
print("REPORTE GENERAL")
print(f"Obreros que cumplieron meta: {(alcanzaron_meta / n_obreros) * 100}%")
print(f"El mejor obrero fue {nombre_max} con {max_produccion} bloques")
print(f"Promedio de producción de la bloquera: {total_bloquera / n_obreros}")