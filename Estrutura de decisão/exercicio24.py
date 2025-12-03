# Faça um programa que leia 2 números e em seguida pergunte ao usuário qual operação ele deseja realizar. O resultado da operação deve ser acompanhado de uma 
# frase que diga se o número é:
# • par ou ímpar;
# • positivo ou negativo;
# • inteiro ou decimal.

numero1 = float(input("Digite o 1° número: "))
numero2 = float(input("Digite o 2° número: "))

operacao = input("Qual a operação desejada?\n+ -> soma\n- -> subtração\n* -> multiplicação\n/ -> divisão\n")

if operacao == "+":
    soma = numero1 + numero2
    print(f'\n{numero1} + {numero2} = {soma}')

    if soma % 2 == 0:
        print(f'{soma} é par')
    else: 
        print(f'{soma} é ímpar')

    if soma > 0:
        print(f'{soma} é positivo')
    elif soma == 0:
        print(f'{soma} é neutro')
    else:
        print(f'{soma} é negativo')

    arredondaSoma = round(soma)

    if soma == arredondaSoma:
        print(f"{soma} é inteiro")
    else:
        print(f'{soma} é decimal')

elif operacao == "-":
    subtracao = numero1 - numero2
    print(f'\n{numero1} - {numero2} = {subtracao}')

    if subtracao % 2 == 0:
        print(f'{subtracao} é par')
    else: 
        print(f'{subtracao} é ímpar')

    if subtracao > 0:
        print(f'{subtracao} é positivo')
    elif subtracao == 0:
        print(f'{subtracao} é neutro')
    else:
        print(f'{subtracao} é negativo')

    arredondaSubtracao = round(subtracao)

    if subtracao == arredondaSubtracao:
        print(f"{subtracao} é inteiro")
    else:
        print(f'{subtracao} é decimal')

elif operacao == "*":
    multiplicacao = numero1 * numero2
    print(f'\n{numero1} * {numero2} = {multiplicacao}')

    if multiplicacao % 2 == 0:
        print(f'{multiplicacao} é par')
    else: 
        print(f'{multiplicacao} é ímpar')

    if multiplicacao > 0:
        print(f'{multiplicacao} é positivo')
    elif multiplicacao == 0:
        print(f'{multiplicacao} é neutro')
    else:
        print(f'{multiplicacao} é negativo')

    arredondaMultiplicacao = round(multiplicacao)

    if multiplicacao == arredondaMultiplicacao:
        print(f"{multiplicacao} é inteiro")
    else:
        print(f'{multiplicacao} é decimal')

elif operacao == "/":
    divisao = numero1 / numero2
    print(f'\n{numero1} / {numero2} = {divisao}')

    if divisao % 2 == 0:
        print(f'{divisao} é par')
    else: 
        print(f'{divisao} é ímpar')

    if divisao > 0:
        print(f'{divisao} é positivo')
    elif divisao == 0:
        print(f'{divisao} é neutro')
    else:
        print(f'{divisao} é negativo')

    arredondaDivisao = round(divisao)

    if divisao == arredondaDivisao:
        print(f"{divisao} é inteiro")
    else:
        print(f'{divisao} é decimal')

else:
    print(f'Erro')