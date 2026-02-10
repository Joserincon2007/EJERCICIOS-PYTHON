while True:
    num = input("\nFactura (0 para salir): ")
    if num == "0":
        break

    cliente = input("Cliente: ")
    monto = float(input("Monto factura: "))
    dias = int(input("Días transcurridos: "))

    interes = 0
    descuento = 0

    if dias > 60:
        interes = monto * 0.08
    elif 31 <= dias <= 59:
        interes = monto * 0.06
    elif dias < 15:
        descuento = monto * 0.02

    total = monto + interes - descuento

    print("Monto base:", monto)
    print("Interés:", interes)
    print("Descuento:", descuento)
    print("Total pagar:", total)