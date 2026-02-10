deuda_total = 12775
pago_actual = 100
diferencia = 125

saldo_pendiente = deuda_total
suma_pagos = 0
contador_pagos = 0

print(f"{'Pago N°':<10} | {'Monto Pago':<15} | {'Saldo Pendiente':<15}")
print("-" * 45)

while suma_pagos < deuda_total:
    contador_pagos += 1
    
    saldo_pendiente -= pago_actual
    suma_pagos += pago_actual
    
    print(f"{contador_pagos:<10} | {pago_actual:<15.2f} | {max(0, saldo_pendiente):<15.2f}")
    
    ultimo_pago = pago_actual
    
    pago_actual += diferencia

print("-" * 45)
print(f"RESULTADOS FINALIZADOS:")
print(f"Número de pagos realizados: {contador_pagos}")
print(f"Monto del último pago: Bs. {ultimo_pago}")