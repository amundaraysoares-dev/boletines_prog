numero = int(input("ingrese un numero: "))
contador = 0
multiplicador = 0
while contador < 11:
    respuesta = numero * multiplicador
    print(numero, "*", multiplicador, ": ", respuesta)
    contador += 1
    multiplicador += 1
