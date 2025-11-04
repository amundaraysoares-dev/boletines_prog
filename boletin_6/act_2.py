num = []
i = 0
a = 0
for i in range(0,8):
    preg = int(input("dime los numeros de la loteria: "))
    if preg > 99:
        print("ese numero es demasiado grande")
        a = 1
        break
    else:
        num.append(preg)
num.sort()
if a == 0:
    print("")
    print("los numeros de la loteria son:")
    print(num)


