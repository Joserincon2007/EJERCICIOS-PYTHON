M = 5.97e24
G = 6.67259e-11

max_f, min_f = 0, 1e99
max_m, suma_m = 0, 0
max_h, min_h = 0, 1e99
suma_f = 0

for i in range(4):
    print(f"\nSatélite {i+1}:")
    m = float(input("Masa (kg): "))
    r = float(input("Altura (m): "))
    
    f = (G * m * M) / (r**2)
    suma_f += f
    suma_m += m
    
    if f > max_f: max_f = f
    if f < min_f: min_f = f
    if m > max_m: max_m = m
    if r > max_h: max_h = r
    if r < min_h: min_h = r
print("\n--- RESULTADOS ---")
print(f"Fuerza Mayor: {max_f} N | Menor: {min_f} N")
print(f"Fuerza Promedio: {suma_f / 4} N")
print(f"Masa Mayor: {max_m} kg")
print(f"Masa Promedio: {suma_m / 4} kg")
print(f"Altura Mayor: {max_h} m | Menor: {min_h} m")