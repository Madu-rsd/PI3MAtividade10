n = input("Digite um número inteiro: ")
d = input("Digite um dígito de 0 a 9: ")

contagem = 0

for numero in n:
    if (numero == d):
        contagem += 1

print("O dígito aparece", contagem, "vezes")