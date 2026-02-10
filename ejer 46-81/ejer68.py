cantidad_encontrados = 0
numero_a_probar = 1

print("Buscando los 3 primeros números perfectos...")

while cantidad_encontrados < 3:
    suma_divisores = 0
    
    for i in range(1, (numero_a_probar // 2) + 1):
        if numero_a_probar % i == 0:
            suma_divisores += i
    
    if suma_divisores == numero_a_probar:
        cantidad_encontrados += 1
        print(f"Número perfecto {cantidad_encontrados}: {numero_a_probar}")
    
    numero_a_probar += 1