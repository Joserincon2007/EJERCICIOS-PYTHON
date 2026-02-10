cantidad, n = 0, 2  

while cantidad < 3:
    if sum(i for i in range(1, n // 2 + 1) if n % i == 0) == n:
        cantidad += 1
        print(f"Perfecto {cantidad}: {n}")
    n += 1