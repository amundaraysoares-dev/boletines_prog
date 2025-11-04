asig = [ "Matemáticas", "Física", "Química", "Historia","Língua"]
notas = []
i = 0
for i in range(0,5):
 print(asig[i])
 preg = int(input("que nota sacaste: "))
 notas.append(preg)

print("")
print("estas son todas tus notas:")
for e in range(0,5):

    print(asig[e], notas[e])
