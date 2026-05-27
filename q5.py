n = input("Digite um número inteiro positivo: ")
n = str(n)
contagem = 0
for digito in n:
    contagem += 1

print("Quantidade de dígitos:", contagem)