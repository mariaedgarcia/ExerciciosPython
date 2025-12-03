# Tendo como dados de entrada um arquivo em Gigabytes, construa um algoritmo que faça a conversão para Megabytes e Kilobytes, usando as seguintes fórmulas:
# Para Megabytes: Gigabytes * 1024
# Para Kilobytes: Gigabytes * 1024 * 1024
# Responda o tamanho do arquivo em Megabytes e o tamanho em Kilobytes.

import math

gigabyte = int(input("Informe o tamanho do arquivo em GB "))

megabyte = gigabyte * 1024
kilobyte = gigabyte * pow(1024, 2)

print(f'{gigabyte}GB equivale a {megabyte} MB')
print(f'{gigabyte}GB equivale a {kilobyte} KB')