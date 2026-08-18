masculino = []
feminino = []
todas_as_alturas = []

for i in range(15):
    gen = input("Digite o seu gênero(masculino ou femino): ")
    if gen == "masculino":
        m = float(input("Digite sua altura: "))
        masculino.append(m)
        todas_as_alturas.append(m)
    else:
        f = float(input("Digite sua altura: "))    
        feminino.append(f)
        todas_as_alturas.append(f)

media_masculina = sum(masculino)/len(masculino)
numeros_de_mulheres = len(feminino)

maior = todas_as_alturas[0]
menor = todas_as_alturas[0]

for i in todas_as_alturas:
    if i > maior:
        maior = i

    if i < menor:
        menor = i

print("A maior altura do grupo é: ", maior)
print("A menor altura do grupo é: ", menor)
print("A média de altura das pessoas do gênero masculino é: ", media_masculina)
print("O número de mulheres é: ", numeros_de_mulheres)
