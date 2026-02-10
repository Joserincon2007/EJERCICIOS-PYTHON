capital = float(input("Capital actual: "))

# 1. Decidir el préstamo según el saldo
if capital < 0:
    prestamo = 10000 - capital
    saldo_final = 10000
elif capital <= 20000:
    prestamo = 20000 - capital
    saldo_final = 20000
else:
    prestamo = 0
    saldo_final = capital

# 2. Repartir el presupuesto
# Primero restamos los gastos fijos
resto = saldo_final - 5000 - 2000
insumos = resto / 2
incentivos = resto / 2

# 3. Mostrar resultados
print(f"Préstamo pedido: {prestamo}")
print(f"Insumos: {insumos}")
print(f"Incentivos: {incentivos}")