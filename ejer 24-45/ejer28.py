monto = float(input("Escriba el monto total de la compra: "))

if monto >= 500000: 
    gastoBanco = monto * 0.55
    prestamo = monto * 0.30
    Fabricante = monto * 0.15
else: 
    gastoBanco = monto * 0.70
    banco = 0
    Fabricante = monto * 0.30
     
intereses = Fabricante * 0.20


print(f"\n--- Resumen de la Operación ---")
print(f"Monto total de la compra: ${monto:,.2f}")
print(f"Inversión de fondos propios: ${gastoBanco:,.2f}")

if banco > 0:
    print(f"Préstamo solicitado al banco: ${banco:,.2f}")
else:
    print("No se solicitó préstamo al banco.")

print(f"Crédito solicitado al fabricante: ${Fabricante:,.2f}")
print(f"Intereses por crédito del fabricante: ${intereses:,.2f}")
print(f"Total a pagar al fabricante (Capital + Intereses): ${(Fabricante + intereses):,.2f}")
