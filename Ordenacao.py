quantidade = int(input("Quantos números você quer ordenar? "))

lista = []
for i in range(quantidade):
    numero = int(input(f"Digite o número {i+1}: "))
    lista.append(numero)

for i in range(len(lista)):
    menor_indice = i
    for j in range(i + 1, len(lista)):
        if lista[j] < lista[menor_indice]:
            menor_indice = j
    lista[i], lista[menor_indice] = lista[menor_indice], lista[i]

print("Lista ordenada:", lista)