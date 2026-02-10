capital = float(input("Capital: "))
tasa = float(input("Tasa anual (%): "))
semanas = int(input("Semanas: "))

dias = semanas * 7

for i in range(dias):
    interes = (capital * tasa / 100) / 365
    capital += interes

print("Capital final:", round(capital,2))