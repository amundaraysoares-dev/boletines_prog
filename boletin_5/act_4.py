hola = int(input("dime un numero: "))
adios = int(input("dime un segundo numero: "))
if hola < adios:
    for i in range(hola, adios):
        if i % 2 == 0:
            print(i)
            continue

if hola > adios:
    for i in range(adios, hola):
        if i % 2 == 0:
            print(i)
            continue



