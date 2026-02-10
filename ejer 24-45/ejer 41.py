hec = float(input("Hectáreas: "))
m2 = hec * 10000

if m2 > 1000000:
    p_pino, p_oyamel, p_cedro = 0.70, 0.20, 0.10
else:
    p_pino, p_oyamel, p_cedro = 0.50, 0.30, 0.20


cant_pino = (m2 * p_pino) * 8 / 10
cant_oyamel = (m2 * p_oyamel) * 15 / 15
cant_cedro = (m2 * p_cedro) * 10 / 18

print(f"Pinos: {int(cant_pino)}")
print(f"Oyameles: {int(cant_oyamel)}")
print(f"Cedros: {int(cant_cedro)}")