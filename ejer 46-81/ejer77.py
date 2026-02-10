pais_total = float(input("Población total del País: "))

total_5_estados = 0
max_pob, min_pob = 0, 1e99
estado_max, estado_min = "", ""
for i in range(5):
    nombre_est = input(f"\nNombre del Estado {i+1}: ")
    m_municipios = int(input(f"¿Cuántos municipios tiene {nombre_est}?: "))
    
    pob_estado = 0
    for j in range(m_municipios):
        habitantes = int(input(f"Habitantes municipio {j+1}: "))
        pob_estado += habitantes
    
    total_5_estados += pob_estado

    if pob_estado > max_pob:
        max_pob = pob_estado
        estado_max = nombre_est
        
    if pob_estado < min_pob:
        min_pob = pob_estado
        estado_min = nombre_est
porcentaje_pais = (total_5_estados / pais_total) * 100

promedio = total_5_estados / 5

print("\n--- RESULTADOS ---")
print(f"Estado con mayor población: {estado_max} ({max_pob})")
print(f"Estado con menor población: {estado_min} ({min_pob})")
print(f"Porcentaje respecto al país: {porcentaje_pais}%")
print(f"Promedio de habitantes por estado: {promedio}")