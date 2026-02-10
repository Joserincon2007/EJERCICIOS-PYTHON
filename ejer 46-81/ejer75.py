for p in range(5):
    print(f"\nPersona {p+1}:")
    peso_anterior = float(input("Peso de la última reunión: "))
    
    suma_basculas = 0
    for b in range(10):
        peso_b = float(input(f"Peso en báscula {b+1}: "))
        suma_basculas += peso_b
    
    promedio_actual = suma_basculas / 10
    diferencia = promedio_actual - peso_anterior
    
    if diferencia > 0:
        print(f"SUBIÓ {diferencia} kilos")
    elif diferencia < 0:
        print(f"BAJÓ {abs(diferencia)} kilos")
    else:
        print("Se mantiene en el mismo peso")