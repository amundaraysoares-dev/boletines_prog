vocales = ["a","e","i","o","u"]
palabra = str(input("Ingresa una palabra: "))
contador = 0
for e in vocales:
    vocal = palabra.count(e)
    print(f" cantidad de vocales {vocales[contador]} en {palabra} es {vocal}")
    contador += 1