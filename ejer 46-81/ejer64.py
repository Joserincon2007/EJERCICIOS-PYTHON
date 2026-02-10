suma_acumulada = 0
exponente = 0
numero_de_terminos = 0

objetivo = 1.99

while suma_acumulada < objetivo:
    termino_actual = 1 / (2**exponente)
    
    suma_acumulada += termino_actual
    
    numero_de_terminos += 1
    exponente += 1

print(f"Resultados de la serie:")
print(f"- Número de términos necesarios: {numero_de_terminos}")
print(f"- Valor de la suma alcanzado: {suma_acumulada}")