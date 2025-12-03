# Faça um programa para uma loja de tintas. O programa deverá pedir o tamanho em metros quadrados da área a ser pintada. 
# Considere que a cobertura da tinta é de 1 litro para cada 3 metros quadrados e que a tinta é vendida em latas de 18 litros, que custam R$ 80,00. 
# Informe ao usuário a quantidades de latas de tinta a serem compradas e o preço total.

import math

m2 = float(input("Qual o tamanho da área em metros quadrados a ser pintada? "))

litrosTinta = m2 / 3
qtdeLatas = math.ceil(litrosTinta / 18)
valor = qtdeLatas * 80

print(f'\nQuantidade de latas de tinta necessárias {qtdeLatas}')
print(f'O valor total da compra fica R$ {valor}')