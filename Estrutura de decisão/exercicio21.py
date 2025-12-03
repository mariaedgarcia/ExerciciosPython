# Faça um programa para um caixa eletrônico. O programa deverá perguntar ao usuário a valor do saque e depois informar quantas notas de cada valor serão 
# fornecidas. As notas disponíveis serão as de 1, 5, 10, 50 e 100 reais. O valor mínimo é de 10 reais e o máximo de 600 reais. 
# O programa não deve se preocupar com a quantidade de notas existentes na máquina.
# • Exemplo 1: Para sacar a quantia de 256 reais, o programa fornece duas notas de 100, uma nota de 50, uma nota de 5 e uma nota de 1;
# • Exemplo 2: Para sacar a quantia de 399 reais, o programa fornece três notas de 100, uma nota de 50, quatro notas de 10, uma nota de 5 e quatro notas de 1

# o // significa que é uma divisão inteira, não retorna as casas decimais
saque = int(input("Informe o valor de saque entre 10 e 600: R$ "))

if saque >= 10 and saque <= 600:

    notas100 = saque // 100
    notas50 = (saque % 100) // 50
    notas10 = ((saque % 100) % 50) // 10
    notas5 = (((saque % 100) % 50) % 10) // 5
    notas1 = ((((saque % 100) % 50) % 10) % 5) // 1

    print(f'\nPara sacar a quantia de {saque} reais, o programa irá fornecer:')

    if notas100 > 0:
        if notas100 == 1:
            print(f'{notas100} nota de 100')
        else:
            print(f'{notas100} notas de 100')

    if notas50 > 0:
        if notas50 == 1:
            print(f'{notas50} nota de 50')
        else:
            print(f'{notas50} notas de 50')

    if notas10 > 0:
        if notas10 == 1:
            print(f'{notas10} nota de 10')
        else:
            print(f'{notas10} notas de 10')

    if notas5 > 0:
        if notas5 == 1:
            print(f'{notas5} nota de 5')
        else:
            print(f'{notas5} notas de 5')

    if notas1 > 0:
        if notas1 == 1:
            print(f'{notas1} nota de 1')
        else:
            print(f'{notas1} notas de 1')

else:
    print(f'Saque inválido!')