trabajador = 0
cotizador_alto = 0
cotizador_bajo = 0
i = 1
while i > trabajador:
    i = i + 1
    precio = int(input("cuanto cobra este trabajador:  "))
    trabajador = trabajador + 1
    if precio >= 1000 and precio <= 1750 :
        cotizador_alto = cotizador_alto + 1
    elif precio < 1000 and precio > 0 :
        cotizador_bajo = cotizador_bajo + 1
    if precio <= 0 :
       break

bajo = (cotizador_bajo * 100) / trabajador

print("cantidad de gente que cobra mas de 1000 y menos de 1750: ",cotizador_alto)
print("gente que cobra menos de 1000: ",bajo,"%")

