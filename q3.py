soma = 0
for valores in range (1,21):
    v = float(input(f"Digite o valor {valores}:"))
    soma += v
    
media = soma/20
print("A média é:", media)