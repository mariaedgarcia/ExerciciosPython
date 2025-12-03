# Tendo como dados de entrada um arquivo em Gigabytes, construa um algoritmo que faça a conversão para Megabytes, usando a seguinte fórmula: Gigabytes * 1024

gigabyte = int(input("Informe o tamanho do arquivo em GB "))

megabyte = gigabyte * 1024

print(f'{gigabyte}GB equivale a {megabyte}MB')