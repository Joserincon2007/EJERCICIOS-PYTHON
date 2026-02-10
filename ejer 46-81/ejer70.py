total_dias = errores = suma_max = suma_min = 0

while True:
    t_max, t_min = map(float, input("Ingrese temperaturas (Máx Mín) o '0 0' para salir: ").split())
    
    if t_max == 0 and t_min == 0: break
    
    total_dias += 1
    if not (14 <= t_max <= 30) or not (14 <= t_min <= 30):
        errores += 1
    
    suma_max += t_max
    suma_min += t_min

if total_dias > 0:
    print(f"\n--- Reporte Climático ---")
    print(f"g. Total días procesados: {total_dias}")
    print(f"h. Medias -> Máx: {suma_max/total_dias:.1f}°C, Mín: {suma_min/total_dias:.1f}°C")
    print(f"i. Cantidad de errores: {errores}")
    print(f"j. Porcentaje de errores: {(errores/total_dias)*100:.1f}%")
else:
    print("No se ingresaron datos.")