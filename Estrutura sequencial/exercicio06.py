# Faça um programa que peça o raio de um círculo, calcule e mostre sua área:

import math

raio = float(input("Informe o valor do raio: "))

area = (math.pi) * (raio*raio)

print(f'A área do círculo é {area:.2f} cm quadrados')