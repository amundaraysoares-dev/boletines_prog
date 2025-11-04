i = 0
base = int(input("dime la base: "))
altura = int(input("dime la altura: "))

if base > 0 and altura > 0:
    respuesta = base * altura
    print("el area es:",respuesta)
elif base < 0 or altura < 0:
    while i < 2:
        print("error: no se puede poner numeros negativos")
        b = int(input("dime la base positiva: "))
        a = int(input("dime la altura positava: "))
        if b > 0 and a > 0:
            respuesta1 = b * a
            print("el area es:",respuesta1)
            break

