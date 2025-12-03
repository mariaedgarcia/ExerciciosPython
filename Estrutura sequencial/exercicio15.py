# Faça um programa que pergunte quanto você ganha por hora e o número de horas trabalhadas no mês. 
# Calcule e mostre o total do seu salário no referido mês, sabendo-se que são descontados 11% para o Imposto de Renda, 8% para o INSS e 5% para o sindicato, 
# faça um programa que nos dê:
# 1.salário bruto.
# 2.quanto pagou ao INSS.
# 3.quanto pagou ao sindicato.
# 4.o salário líquido.
# 5.calcule os descontos e o salário líquido, conforme a tabela abaixo:

# + Salário Bruto : R$ foi
# - IR (11%) : R$
# - INSS (8%) : R$ foi 
# - Sindicato ( 5%) : R$
# = Salário Liquido : R$
# Obs.: Salário Bruto - Descontos = Salário Líquido.

valorHora = float(input("Informe o valor que você ganha por hora: "))
qtdeHoras = float(input("Informe a quantidade de horas trabalhadas no mês: "))

salarioBruto = valorHora * qtdeHoras
impostoRenda = salarioBruto * 0.11
inss = salarioBruto * 0.08
sindicato = salarioBruto * 0.05
descontos = impostoRenda + inss + sindicato

salarioLiquido = salarioBruto - descontos
print(f'O seu salário líquido é de R$ {salarioLiquido}')