dia = int(input("Día: "))
mes = int(input("Mes: "))
año = int(input("Año: "))
print(f"Edad: {2026 - año}")
d_m = (mes * 100) + dia

if d_m <= 120: signo = "Capricornio"
elif d_m <= 219: signo = "Acuario"
elif d_m <= 320: signo = "Piscis"
elif d_m <= 420: signo = "Aries"
elif d_m <= 521: signo = "Tauro"
elif d_m <= 621: signo = "Géminis"
elif d_m <= 722: signo = "Cáncer"
elif d_m <= 823: signo = "Leo"
elif d_m <= 922: signo = "Virgo"
elif d_m <= 1022: signo = "Libra"
elif d_m <= 1121: signo = "Escorpión"
elif d_m <= 1221: signo = "Sagitario"
else: signo = "Capricornio"

print(f"Tu signo es: {signo}")