f = 1
k = int(input("dime la cantidad de numeros:  "))
for l in range(k):
    n = int(input("dime un numero: "))
    for i in range(1,n+1):
        f =  f*i
        print(i," - ",f)
        if i == n:
            f = 1
            break