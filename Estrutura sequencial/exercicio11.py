# Faça um programa que peça 2 números inteiros e um número real. Calcule e mostre:
# O produto do dobro do primeiro com metade do segundo.
# A soma do triplo do primeiro com o terceiro.
# O terceiro elevado ao cubo.
import math

n1 = int(input("Digite um 1° número: "))
n2 = int(input("Digite um 2° número: "))
n3 = float(input("Digite um 3° número: "))

calculo1 = (2 * n1) * (n2 / 2)
calculo2 = (3 * n1) + n3
calculo3 = pow(n3, 3)

print(f'\nO produto do dobro do {n1} com metade do {n2} = {calculo1}')
print(f'A soma do triplo do {n1} com o {n3} = {calculo2}')
print(f'{n3} elevado ao cubo = {calculo3}')