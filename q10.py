vendas = []
soma = 0
contador = 0

for i in range(1, 7):
    n = int(input(f"Digite as vendas do {i}º mês: "))
    vendas.append(n)
    soma += n

media = soma / 6

for x in vendas:
    if (x > media):
        contador += 1

print("Vendas totais:", soma)
print("Média mensal:", media)
print("Meses acima da média:", contador)