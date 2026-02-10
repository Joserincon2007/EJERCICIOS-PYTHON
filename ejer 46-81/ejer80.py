n_estados = int(input("¿Cuántos estados procesará?: "))

max_porc_prof_des = -1
estado_ganador = 0

for e in range(n_estados):
    cod_est = int(input("\nCódigo del Estado (2 dígitos): "))
    n_ciudades = int(input(f"¿Cuántas ciudades tiene el estado {cod_est}?: "))
    
    total_prof_est = 0
    total_prof_des_est = 0

    for c in range(n_ciudades):
        cod_ciu = int(input(f"  Código Ciudad (4 dígitos, termina en {cod_est}): "))
        n_municipios = int(input(f"  ¿Cuántos municipios tiene la ciudad {cod_ciu}?: "))
        
        personas_especiales_ciudad = 0
        total_personas_ciudad = 0

        for m in range(n_municipios):
            cod_mun = int(input(f"    Código Municipio (6 dígitos): "))
            n_personas = int(input(f"    ¿Cuántas personas censadas en el municipio {cod_mun}?: "))
            
            personas_especiales_mun = 0 

            for p in range(n_personas):
                edad = int(input("      Edad: "))
                educacion = input("      Nivel Educación (N/B/S/P): ").upper()

                situacion = input("      Situación (D/E): ").upper()

                if situacion == "D" and educacion == "N" and edad > 25:
                    personas_especiales_mun += 1
                if educacion == "P":
                    total_prof_est += 1
                    if situacion == "D":
                        total_prof_des_est += 1
                
                total_personas_ciudad += 1

            print(f"    -> Municipio {cod_mun}: {personas_especiales_mun} personas especiales.")
            personas_especiales_ciudad += personas_especiales_mun

        if total_personas_ciudad > 0:
            if personas_especiales_ciudad > (total_personas_ciudad * 0.5):
                print(f"  *** Ciudad {cod_ciu} tiene más del 50% de personas especiales.")
    if total_prof_est > 0:
        porc_prof_des = (total_prof_des_est / total_prof_est) * 100
        if porc_prof_des > max_porc_prof_des:
            max_porc_prof_des = porc_prof_des
            estado_ganador = cod_est

print("\n" + "="*30)
print(f"Estado con mayor % de profesionales desempleados: {estado_ganador} ({max_porc_prof_des:.2f}%)")