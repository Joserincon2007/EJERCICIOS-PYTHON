tempe = float(input("ingresa la temperatura en fahrenheit:"))

if tempe > 85:
    deporte = "natacion"
elif tempe < 70:
    deporte = "tenis"
elif tempe < 32:
    deporte = "golf"
elif tempe < 10:
    deporte = "esqui"
else:
    deporte= "marcha"

print("el deporte apropiado es:", deporte)
    