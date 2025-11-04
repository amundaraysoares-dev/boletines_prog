a = 0
b = 0
c = 0

for i in range(10):
    pregunta = int(input("dime un numero:"))
    formula = pregunta % 10
    if pregunta < 0:
        a = a + 1
    elif pregunta > 0:
        b = b + 1
    if formula == 0:
        c = c + 1
print("numeros negativos",a)
print("numeros positivos",b)
print("ceros",c)