# Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. Calcule e mostre o total do seu salário no referido mês.

valorHora = float(input("Quanto você ganha por hora? "))
horasMes = float(input("Quantas horas você trabalha por mês? "))

salario = valorHora * horasMes

print(f'Seu salário é R$ {salario}')