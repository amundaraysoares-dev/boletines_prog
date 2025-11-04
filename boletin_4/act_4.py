u = ["", "un", "dous", "tres", "catro", "cinco", "seis", "sete", "oito", "nove"]
e = ["dez", "once", "doce", "trece", "catorce", "quinze","dezaseis", "dezasete", "dezaoito", "dezanove"]
d = ["", "", "vinte", "trinta", "corenta", "cincuenta", "sesenta", "setenta", "oitenta", "noventa"]
numero = int(input("dime el numero entre el 1 y el 99: "))
if numero >= 1 and numero < 10:
    print(u[numero])
elif numero >= 10 and numero < 20:
    resultado = (numero % 10 )
    print(e[resultado])
elif numero >= 20 and numero < 100 :
    operacion = (numero / 10 )
    segundo = (numero % 10)
    entero = (int(operacion))
    if segundo == 0:
        print(d[entero])
    else:
        print(d[entero],"e",u[segundo])
else:
    print("el numero es invalido")