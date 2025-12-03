# Faça um programa para o cálculo de uma folha de pagamento, sabendo que os descontos são do Imposto de Renda, que depende do salário bruto (conforme tabela abaixo) 
# e 3% para o Sindicato e que o FGTS corresponde a 11% do Salário Bruto, mas não é descontado (é a empresa que deposita). 
# O Salário Líquido corresponde ao Salário Bruto menos os descontos. O programa deverá pedir ao usuário o valor da sua hora e a quantidade de horas trabalhadas no mês.
# Desconto do IR: - Salário Bruto até 900 (inclusive) - isento - Salário Bruto até 1500 (inclusive) - desconto de 5% - 
# Salário Bruto até 2500 (inclusive) - desconto de 10% - Salário Bruto acima de 2500 - desconto de 20%
# Imprima na tela as informações, dispostas conforme o exemplo abaixo. No exemplo o valor da hora é 5 e a quantidade de hora é 220.
# Salário Bruto: (5 * 220)        : R$ 1100,00
# (-) IR (5%)                     : R$   55,00
# (-) INSS ( 10%)                 : R$  110,00
# FGTS (11%)                      : R$  121,00
# Total de descontos              : R$  165,00
# Salário Liquido                 : R$  935,00

valorHora = float(input("Informe o valor da sua hora: R$ "))
qtdeHoras = float(input("Informe a quantidade de horas trabalhadas no mês: "))

salarioBruto = valorHora * qtdeHoras

# Imposto de rende
if salarioBruto <= 900:
    desconto = 0
    impostoRenda = salarioBruto * 0

elif salarioBruto <= 1500:
    desconto = 0.05
    impostoRenda = salarioBruto * desconto

elif salarioBruto <= 2500:
    desconto = 0.1
    impostoRenda = salarioBruto * desconto

else:
    desconto = 0.2
    impostoRenda = salarioBruto * desconto

inss = salarioBruto * 0.10
fgts = salarioBruto * 0.11
descontos = impostoRenda + inss
salarioLiquido = salarioBruto - descontos

print(f'\n--- FOLHA DE PAGAMENTO ---')
print(f'Salário Bruto: ({valorHora:.2f} * {qtdeHoras})   : R$ {salarioBruto:.2f}')
print(f'(-) IR ({desconto})                      : R$   {impostoRenda:.2f}')
print(f'(-) INSS (10%)                  : R$  {inss:.2f}')
print(f'FGTS (11%)                      : R$  {fgts:.2f}')
print(f'Total de descontos              : R$  {descontos:.2f}')
print(f'Salário Liquido                 : R$  {salarioLiquido:.2f}')