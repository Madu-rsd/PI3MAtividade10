divisiveis = []

for n in range(8):
    numero = int(input(f"Digite o {n+1}° número: "))

    if (numero % 4 == 0):
        divisiveis.append(numero)

print("Números divisíveis por 4:")

for num in divisiveis:
    print(num)