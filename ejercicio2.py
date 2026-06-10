numeros = []

while True:
    try:
        for x in range (8):
            numero = int(input("Ingrese numeros enteros: "))
            numeros.append(numero)
        break
    except:
        print("ERROR!Ingresa un numero entero , que no contenga letras ni espacios!")
else:
    print("ERROR!Ingresa un numero entero , que no contenga letras ni espacios!")

numero_mayor = numeros[0]
numero_menor = numeros[0]

for numero in numeros:

    if numero > numero_mayor:
        numero_mayor = numero

    if numero < numero_menor:
        numero_menor = numero



print("lista:", numeros)
print("numero mayor:", numero_mayor)
print("numero menor:", numero_menor)
print("cantidad de elementos:", len(numeros))
    