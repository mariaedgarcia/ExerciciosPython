# João, um pescador, comprou um microcomputador para controlar o rendimento diário de seu trabalho. 
# Toda vez que ele traz um peso de peixes maior que o estabelecido pelo regulamento de pesca do estado de São Paulo (50 quilos)
# deve pagar uma multa de R$ 4,00 por quilo excedente. João precisa que você faça um programa que leia a variável peso (peso de peixes) e calcule o excesso. 
# Gravar na variável excesso a quantidade de quilos além do limite e na variável multa o valor da multa que João deverá pagar. 
# Imprima os dados do programa com as mensagens adequadas.

peso = float(input("Informe o peso dos peixes em Kg: "))

if peso > 50:
    kgExcedente = peso - 50
    print(f'Peso foi excedido em {kgExcedente} Kg')

    multa = 4 * kgExcedente
    print(f'O valor da multa a ser paga é de R$ {multa}')

else:
    print(f'Tudo certinho, divou!!')