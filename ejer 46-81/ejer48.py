print("F  C  K  R")  
for F in range(28, 55):  
    C = 5 * (F - 32) / 9
    K = C + 273.15
    R = F + 459.67
    print(F, round(C,2), round(K,2), round(R,2))


print("\nTabla de temperaturas")
print("F  C  K  R")
for F in range(450, 951, 50):
    C = 5 * (F - 32) / 9
    K = C + 273.15
    R = F + 459.67
    print(F, round(C,2), round(K,2), round(R,2))


print("\nTabla de temperaturas")
print("F  C  K  R")
for F in range(-50, 251, 10):
    C = 5 * (F - 32) / 9
    K = C + 273.15
    R = F + 459.67
    print(F, round(C,2), round(K,2), round(R,2))
