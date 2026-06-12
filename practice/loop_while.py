# contador = 0
# while contador < 5:
#     print(contador)
#     contador+=1

numero = -1
while numero < 0:
    try:
        numero = int(input("Escribe un numero positivo"))
    except:
        print("Debe ser un numero valido")