N = ["T","R","W","A","G","M","Y","F","P","D","X","B","N","J","Z","S","Q","V","H","L","C","K","E"]
pregunta = int(input("dime una pregunta: "))
if pregunta < 100000000:
    letra = pregunta % 23
    print(pregunta,N[letra])