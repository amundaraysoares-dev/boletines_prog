import math

def menu():
    print("1 cuadrado")
    print("2 Triangulo")
    print("3 Circulo")
    return

menu()

pregunta = int(input("dime un numero: "))
if pregunta == 1:
    print("cuadrado")
    cuadrado = int(input("dime cueçanto mide su lado: "))
    print(cuadrado * cuadrado)
elif pregunta == 2:
    print("triangulo")
    base = int(input("dime la base: "))
    altura = int(input("dime la altura: "))
    print((base * altura)/2)
elif pregunta == 3:
    print("circulo")
    circulo = int(input("dime el radio: "))
    print(math.pi * (circulo * 2))