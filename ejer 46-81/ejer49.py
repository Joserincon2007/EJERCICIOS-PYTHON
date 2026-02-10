personas = [
    [1, 1, 1],
    [1, 1, 0],
    [1, 0, 1],
    [0, 1, 1],
    [1, 0, 0],
    [0, 1, 0],
    [0, 0, 1],
    [0, 0, 0],
    [1, 1, 1],
    [0, 1, 1]
]


todas = 0
solo_12 = 0
solo_13 = 0
solo_23 = 0
primera = 0
segunda = 0
tercera = 0
ninguna = 0


for p in personas:
    p1 = p[0]
    p2 = p[1]
    p3 = p[2]

    
    if p1 == 1 and p2 == 1 and p3 == 1:
        todas += 1
    if p1 == 1 and p2 == 1 and p3 == 0:
        solo_12 += 1
    if p1 == 1 and p2 == 0 and p3 == 1:
        solo_13 += 1
    if p1 == 0 and p2 == 1 and p3 == 1:
        solo_23 += 1
    if p1 == 1:
        primera += 1
    if p2 == 1:
        segunda += 1
    if p3 == 1:
        tercera += 1
    if p1 == 0 and p2 == 0 and p3 == 0:
        ninguna += 1


print("a. Correctas las tres:", todas)
print("b. Solo primera y segunda:", solo_12)
print("c. Solo primera y tercera:", solo_13)
print("d. Solo segunda y tercera:", solo_23)
print("e. Primera por lo menos:", primera)
print("f. Segunda por lo menos:", segunda)
print("g. Tercera por lo menos:", tercera)
print("h. Ninguna correcta:", ninguna)
