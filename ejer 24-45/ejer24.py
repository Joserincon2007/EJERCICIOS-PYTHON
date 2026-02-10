conceptoInteres= 0.3
valorInversion=float(input("Ingrese el valor a invertir:"))
valorInteres=valorInversion*conceptoInteres
if valorInteres>7000:
    valorTotal=valorInteres+valorInversion
    print("El valor total es:",valorTotal)
    print("El valor del interes es:",valorInteres)
else:
    print("el valor total es:",valorInversion)
    print("El valor del interes es:0")