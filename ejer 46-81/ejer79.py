n_autores = int(input("¿Cuántos autores son?: "))

total_libros = 0
libros_cf = 0
libros_romance = 0
max_libros_autor = 0
apellido_top_autor = ""

for i in range(n_autores):
    apellido = input(f"\nApellido del autor {i+1}: ")
    cant_libros = int(input(f"¿Cuántos libros escribió {apellido}?: "))
   
    suma_paginas = 0
    max_paginas = 0
    cod_libro_mas_paginas = ""
    
    for j in range(cant_libros):
        codigo = input(f"  Código del libro {j+1}: ")

        genero = int(input("  Género (1-7): "))
        paginas = int(input("  Número de páginas: "))
        

        suma_paginas += paginas

        if paginas > max_paginas:
            max_paginas = paginas
            cod_libro_mas_paginas = codigo
        total_libros += 1
        if genero == 1: 
            libros_cf += 1
        elif genero == 2: 
            libros_romance += 1
        
    print(f"\nAUTOR: {apellido}")
    print(f"Total páginas escritas: {suma_paginas}")
    print(f"Libro más largo: {cod_libro_mas_paginas} ({max_paginas} págs)")
    if cant_libros > max_libros_autor:
        max_libros_autor = cant_libros
        apellido_top_autor = apellido
print("\n" + "="*30)
print("REPORTE GENERAL LIBRERÍA")
if total_libros > 0:
    porc_cf = (libros_cf / total_libros) * 100
    print(f"Porcentaje Ciencia Ficción: {porc_cf}%")
print(f"Libros CF y Romance en total: {libros_cf + libros_romance}")
print(f"Autor con más libros: {apellido_top_autor} ({max_libros_autor} libros)")