#Faça um programa que leia 4 notas, mostre as notas e a média na tela.

notas = [0] * 4 
soma = 0

for i in range(4):
    notas[i] = float(input(f'Digite a {i + 1}° nota: '))
    soma += notas[i]

media = soma / 4


for i in range(4):
    print(f'Nota {i + 1}: {notas[i]:.2f}')

print(f'A média dessas notas é de {media:.2f}')