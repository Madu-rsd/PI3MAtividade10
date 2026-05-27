n = int(input("Digite um número: "))

for linha in range(n, 0, -1):
    for estrela in range(linha):
        print("*", end="")
    
    print()
    