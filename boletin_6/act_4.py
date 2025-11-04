asig = [ "Matemáticas", "Física", "Química", "Historia","Língua"]
notas = []
susp = []
i = 0
final = 0
for i in range(0,5):
 print("")
 print(asig[i])
 preg = int(input("que nota sacaste: "))
 if preg >= 5:
    notas.append(preg)
 else:
     final = final + 1
     susp.append(asig[i])

print("")
print("estas son las asisgnaturas que tienes que tienes que repetir: ")
for e in range(0,final):
    print(susp[e])
