continuar = "s"

while continuar.lower() == "s":
    print("\n--- INGRESO DE DATOS DEL TRABAJADOR ---")
    nombre = input("Nombre del empleado: ")
    cedula = input("Cédula: ")
    
    print("Categoría: 1-Obrero, 2-Administrativo, 3-Ejecutivo")
    categoria = int(input("Seleccione la opción (1, 2 o 3): "))

    if categoria == 1:
        sueldo_basico = 100000
    elif categoria == 2:
        sueldo_basico = 165500
    elif categoria == 3:
        sueldo_basico = 250000
    else:
        print("Categoría no válida. Se asignará sueldo base 0.")
        sueldo_basico = 0

    hijos = int(input("Cantidad de hijos: "))
    asistencia = int(input("Días asistidos (de 30 días): "))

    hijos_validos = hijos if hijos <= 5 else 5
    monto_hijos = sueldo_basico * (0.10 * hijos_validos)

    monto_asistencia = 0
    if asistencia > (30 * 0.95):
        monto_asistencia = sueldo_basico * 0.05

    caja_ahorro = sueldo_basico * 0.10
    seguro_social = sueldo_basico * 0.02

    sueldo_neto = (sueldo_basico + monto_hijos + monto_asistencia) - (caja_ahorro + seguro_social)

    print("\n" + "="*40)
    print(f"REGISTRO SALARIAL - {nombre.upper()}")
    print("-"*40)
    print(f"Cédula:          {cedula}")
    print(f"Sueldo Básico:   ${sueldo_basico:,.2f}")
    print(f"Caja de Ahorros: ${caja_ahorro:,.2f}")
    print(f"Seguro Social:   ${seguro_social:,.2f}")
    print(f"Bonos (H/Asist): ${(monto_hijos + monto_asistencia):,.2f}")
    print(f"SUELDO NETO:     ${sueldo_neto:,.2f}")
    print("="*40)

    continuar = input("\n¿Desea procesar otro empleado? (s/n): ")

print("\nProceso finalizado.")