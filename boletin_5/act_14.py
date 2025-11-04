num = 0
for i in range (10):
    pregunta = int(input("dime 10 numeros:"))
    if pregunta == 999:
        break
    else:
        num = num + pregunta
print(num)