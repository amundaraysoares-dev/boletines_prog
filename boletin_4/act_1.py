pregunta = input("¿Que producto es? ")
print(pregunta)
cantidada = int(input("cantidada de producto: "))

if cantidada <=100:
    print(pregunta,"es un artigo de consumo baixo")
elif cantidada >100 and cantidada <=500:
    print(pregunta,"es un artigo de consumo medio")
elif cantidada >500 and cantidada <=1000:
    print(pregunta,"es un artigo de consumo alto")
elif cantidada >1000:
    print(pregunta,"es un artigo de primera necesidade")