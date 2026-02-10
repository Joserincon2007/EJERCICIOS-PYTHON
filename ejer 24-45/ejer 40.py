ant, act = float(input("Anterior: ")), float(input("Actual: "))
aseo = float(input("Aseo: "))
con = act - ant

if con <= 100: p = 2622.0
elif con <= 300: p = con * 79.78
elif con <= 500: p = con * 89.52
else: p = con * 97.95

print(f"Total: {p + aseo} Bs.")