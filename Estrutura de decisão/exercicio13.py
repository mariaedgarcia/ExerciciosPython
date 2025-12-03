# Faça um programa que leia um número e exiba o dia correspondente da semana. (1-Domingo, 2- Segunda, etc.), 
# se digitar outro valor deve aparecer valor inválido.

diaSemana = ["Domingo", "Segunda", "Terça", "Quarta", "Quinta", "Sexta", "Sábado"]

numero = int(input("Digite um número entre 1 e 7: "))

if numero >= 1 and numero <= 7:
    # peguei o array e do num digitado tiro 1, pq o array começa em zero
    print(f'O dia correspondente é {numero}-{diaSemana[numero-1]}')

else:
    print(f'Valor inválido')
