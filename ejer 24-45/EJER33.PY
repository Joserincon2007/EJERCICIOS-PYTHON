nombre = input("nombre del cliente:")
monto = float(input("cual es el monto de su compra:"))

if monto < 500:
    porcentaje = 0
elif monto <=1000:
    porcentaje = 0.05 
if monto <= 7000:
    porcentaje = 0.11
elif monto <= 15000:
    porcentaje = 0.18
else:
    porcentaje = 0.25

dinero_descontado = monto * porcentaje
total_pagar = monto - dinero_descontado

print("nombre cliente:", nombre)
print("monto de la compra:", monto)
print("dewscuento recibido:", dinero_descontado)
print("monto total a pagar:", total_pagar)