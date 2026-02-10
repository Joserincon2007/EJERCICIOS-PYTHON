SueldoBase=float(input("Ingrese el sueldo base del empleado"))
if( SueldoBase<400000):
    descuento15= SueldoBase *0.15
    print(f"el sueldo base con el 15% es:{descuento15}")
else:
    descuento12 = SueldoBase * 0.12
    print(f"el sueldo base con el 12% es: {descuento12}")