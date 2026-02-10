import math
figura = input("Digite el nombre de la figura (triangulo, circulo, rectangulo): ").lower().strip()

if figura == "triangulo":
    b = float(input("digite la base: "))
    h = float(input("digite la altura: "))
    areaT = (b * h)/2
    print(f"el area del trinagulo es: {areaT}")
if figura == "circulo":
    r = float(input("digite el radio del circulo: "))
    radio =math.pi * r * r
    print(f"el radio del circulo es: {radio}")
if figura == "rectangulo" :
    b = float(input("digite la base: "))
    h = float(input("digite la altura: "))
    areaR = b * h
    print(f"el area del rectangulo es: {areaR}")    
    

