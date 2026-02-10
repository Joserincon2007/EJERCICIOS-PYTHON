suma = 0
k = 1

while suma + ((k**2 + 1) / k) <= 1000:
    suma += (k**2 + 1) / k
    k += 1

print("Cantidad de términos:", k-1)
print("Suma alcanzada:", suma)