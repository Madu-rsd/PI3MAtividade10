numeros = []
soma = 0

for i in range(1, 6):
    n = float(input(f"Digite o {i}º número: "))
    numeros.append(n)
    soma += n

maior = max(numeros)
menor = min(numeros)
media = soma / 5

print("Maior número:", maior)
print("Menor número:", menor)
print("Média aritmética:", media)