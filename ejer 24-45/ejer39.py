precio = float(input("Precio inicial: "))
deva_auto = float(input("Devaluación anual del auto (%): "))
incre_tierra = float(input("Incremento anual del terreno (%): "))

total_deva = precio * (deva_auto / 100) * 3
total_incre = precio * (incre_tierra / 100) * 3

if total_deva <= (total_incre / 2):
    print("Compra el automóvil")
else:
    print("Compra el terreno")