g = int(input("¿Cuántos grupos hay?: "))
suma_año = 0

for i in range(g):
    print(f"\n--- GRUPO {i+1} ---")
    n = int(input(f"¿Cuántos alumnos tiene el grupo {i+1}?: "))
    suma_grupo = 0
    
    for j in range(n):
        print(f"  Alumno {j+1}:")
        m = int(input(f"    ¿Cuántas materias lleva el alumno {j+1}?: "))
        suma_alumno = 0
        
        for k in range(m):
            print(f"      Materia {k+1}:")
            n1 = float(input("        Nota 1: "))
            n2 = float(input("        Nota 2: "))
            n3 = float(input("        Nota 3: "))
            
            promedio_materia = (n1 + n2 + n3) / 3
            suma_alumno += promedio_materia
        
        prom_alumno = suma_alumno / m
        print(f"  > Promedio Alumno {j+1}: {prom_alumno:.2f}")
        suma_grupo += prom_alumno
        
    prom_grupo = suma_grupo / n
    print(f"--- Promedio Grupo {i+1}: {prom_grupo:.2f} ---")
    suma_año += prom_grupo

print(f"\nPROMEDIO TOTAL DEL AÑO ESCOLAR: {suma_año / g:.2f}")