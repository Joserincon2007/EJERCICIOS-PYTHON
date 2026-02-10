monto = int(input("ingresa la cantidad total en bolivares: "))


b50000 = monto // 50000        
monto = monto % 50000     

b20000 = monto // 20000
monto = monto % 20000

b10000 = monto // 10000
monto = monto % 10000

b5000 = monto // 5000
monto = monto % 5000

b2000 = monto // 2000
monto = monto % 2000

b1000 = monto // 1000
monto = monto % 1000

b500 = monto // 500
monto = monto % 500

b100 = monto // 100
monto = monto % 100

b50 = monto // 50
monto = monto % 50

b20 = monto // 20
monto = monto % 20

b10 = monto // 10
monto = monto % 10


print("Desglose de billetes:")
print("billetes de 50000:", b50000)
print("billetes de 20000:", b20000)
print("billetes de 10000:", b10000)
print("billetes de 5000:", b5000)
print("billetes de 2000:", b2000)
print("billetes de 1000:", b1000)
print("billetes de 500:", b500)
print("billetes de 100:", b100)
print("billetes de 50:", b50)
print("billetes de 20:", b20)
print("billetes de 10:", b10)