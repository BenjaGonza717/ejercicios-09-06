numeros = []
suma = 0

for x in range(5):
    numero = int(input("Ingrese un numero "))
    numeros.append(numero)

suma += numero
promedio = suma / len(numeros)

print("lista:", numeros )
print("suma:", suma)
print("promedio:", promedio)
