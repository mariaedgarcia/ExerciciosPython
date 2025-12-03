# As Organizações Tabajara resolveram dar um aumento de salário aos seus colaboradores e lhe contraram para desenvolver o programa que calculará os reajustes. 
# Faça um programa que recebe o salário de um colaborador e o reajuste segundo o seguinte critério, baseado no salário atual:
# salários até R$ 280,00 (incluindo) : aumento de 20%
# salários entre R$ 280,00 e R$ 700,00 : aumento de 15%
# salários entre R$ 700,00 e R$ 1500,00 : aumento de 10%
# salários de R$ 1500,00 em diante : aumento de 5% Após o aumento ser realizado, informe na tela:
# o salário antes do reajuste;
# o percentual de aumento aplicado;
# o valor do aumento;
# o novo salário, após o aumento.

salario = float(input("Qual o salário do colaborador? R$ "))

if salario <= 280:
    aumento = 0.20 * salario
    novoSalario = salario + aumento

    print(f'\nO salário antes do reajuste era: R$ {salario}')
    print(f'O percentual de aumento foi de: 20%')
    print(f'O valor do aumento foi: R$ {aumento}')
    print(f'O salário após o aumento é: R$ {novoSalario}')

elif salario > 280 and salario <= 700:
    aumento = 0.15 * salario
    novoSalario = salario + aumento

    print(f'\nO salário antes do reajuste era: R$ {salario}')
    print(f'O percentual de aumento foi de: 15%')
    print(f'O valor do aumento foi: R$ {aumento}')
    print(f'O salário após o aumento é: R$ {novoSalario}')

elif salario > 700 and salario <= 1500:
    aumento = 0.10 * salario
    novoSalario = salario + aumento

    print(f'\nO salário antes do reajuste era: R$ {salario}')
    print(f'O percentual de aumento foi de: 10%')
    print(f'O valor do aumento foi: R$ {aumento}')
    print(f'O salário após o aumento é: R$ {novoSalario}')

else:
    aumento = 0.05 * salario
    novoSalario = salario + aumento

    print(f'\nO salário antes do reajuste era: R$ {salario}')
    print(f'O percentual de aumento foi de: 5%')
    print(f'O valor do aumento foi: R$ {aumento}')
    print(f'O salário após o aumento é: R$ {novoSalario}')