P = int(input("ingrese el valor de P:"))
Q = int(input("ingrese el valor de Q:"))
 
resultado = (P**3) + (Q**4) - (2 * (P**2))

if resultado >680:
    print("los valores satisfacen la expresion")
    print("valor de P:", P)
    print("valor de Q:", Q)
else:
    print("los valores NO se cumplen")