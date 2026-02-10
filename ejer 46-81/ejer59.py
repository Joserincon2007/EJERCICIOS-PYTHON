n = int(input("Cantidad de alumnos: "))

menor_prog = 999
no_ingles = 0
si_ingles = 0
aprueban_todo = 0
suma_prog = 0
reprob_mat = 0
presentaron_mat = 0

for i in range(n):
    print(f"\nAlumno {i+1}")
    mat = float(input("Matemática: "))
    prog = float(input("Programación: "))
    ing = float(input("Inglés: "))

    if prog < menor_prog:
        menor_prog = prog

    if ing == 0:
        no_ingles += 1
    else:
        si_ingles += 1

    if mat >= 10 and prog >= 10 and ing >= 10:
        aprueban_todo += 1

    suma_prog += prog

    if mat > 0:
        presentaron_mat += 1
        if mat < 10:
            reprob_mat += 1

print("\nRESULTADOS")
print("Menor nota programación:", menor_prog)
print("Porcentaje no presentaron inglés:", round((no_ingles / si_ingles)*100,2) if si_ingles>0 else 0,"%")
print("Aprobaron todo:", aprueban_todo)
print("Promedio programación:", round(suma_prog/n,2))
print("Porcentaje reprobados matemáticas:", round((reprob_mat / presentaron_mat)*100,2),"%")