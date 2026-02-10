
dep1 = float(input("Ingrese las ventas del Departamento 1: "))
dep2 = float(input("Ingrese las ventas del Departamento 2: "))
dep3 = float(input("Ingrese las ventas del Departamento 3: "))


salario_base = float(input("Ingrese el salario mensual base de los vendedores: "))

ventas_totales = dep1 + dep2 + dep3

limite = ventas_totales * 0.33

print(f"\n--- Reporte de Pagos ---")
print(f"Total de ventas globales: ${ventas_totales:,.2f}")
print(f"Meta por departamento (33%): ${limite:,.2f}")


if dep1 > limite:
    pago_dep1 = salario_base + (salario_base * 0.20)
    print(f"Depto 1: Superó la meta. Salario con incentivo: ${pago_dep1:,.2f}")
else:
    print(f"Depto 1: No superó la meta. Salario base: ${salario_base:,.2f}")

if dep2 > limite:
    pago_dep2 = salario_base + (salario_base * 0.20)
    print(f"Depto 2: Superó la meta. Salario con incentivo: ${pago_dep2:,.2f}")
else:
    print(f"Depto 2: No superó la meta. Salario base: ${salario_base:,.2f}")

if dep3 > limite:
    pago_dep3 = salario_base + (salario_base * 0.20)
    print(f"Depto 3: Superó la meta. Salario con incentivo: ${pago_dep3:,.2f}")
else:
    print(f"Depto 3: No superó la meta. Salario base: ${salario_base:,.2f}")