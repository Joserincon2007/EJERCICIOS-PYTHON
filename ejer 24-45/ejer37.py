a = int(input("Lado A: "))
b = int(input("Lado B: "))
c = int(input("Lado C: "))

lados = [a, b, c]
lados.sort()  
if lados[0] + lados[1] > lados[2]:
  
    if a == b == c:
        tipo = "Equilátero"
    elif a == b or b == c or a == c:
        tipo = "Isósceles"
    else:
        tipo = "Escaleno"
    
    s = (a + b + c) / 2
    area = (s * (s - a) * (s - b) * (s - c)) ** 0.5
    
    print(f"Es un triángulo {tipo} con área: {area:.2f}")
else:
    print("No es un triángulo")