produtos = []
soma = 0

for i in range(1, 8):
    n = float(input(f"Digite o consumo do {i}º produto em kg: "))
    produtos.append(n)
    soma += n

maior = max(produtos)
indice = produtos.index(maior) + 1

print("Consumo total:", soma, "kg")
print("Produto que mais consome:", indice)