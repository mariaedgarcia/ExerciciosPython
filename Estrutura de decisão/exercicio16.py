# Faça um programa que calcule as raízes de uma equação do segundo grau, na forma 
# ax2 + bx + c. O programa deverá pedir os valores de a, b e c e fazer as consistências, 
# informando ao usuário nas seguintes situações:
# • Se o usuário informar o valor de A igual a zero, a equação não é do segundo grau e o programa não deve fazer pedir os demais valores, sendo encerrado;
# • Se o delta calculado for negativo, a equação não possui raizes reais. Informe ao usuário e encerre o programa;
# • Se o delta calculado for igual a zero a equação possui apenas uma raiz real; informe-a ao usuário;
# • Se o delta for positivo, a equação possui duas raiz reais; informe-as ao usuário

import math

print(f'Vamos fazer uma equação do 2° ?!\nA sua estrutura é a seguinte: ax2 + bx + c')
a = int(input("Dê um valor para a: "))

if a == 0:
    print(f'Essa equação não é do 2°! Tchauzinho :)')

else:
    b = int(input("Dê um valor para b: "))
    c = int(input("Dê um valor para c: "))

    print(f'\nVocê arrasou até agora, parabéns!\nA estrutura está assim: ({a})x2 + ({b})x + ({c})')

    delta = pow(b, 2) - 4 * (a) * (c)

    if delta < 0:
        print(f'Delta = {delta}\nNão existem raizes reais quando o delta é negativo.\nFim!')

    elif delta == 0:
        print(f'Delta = {delta}\nEle vai ter duas raizes iguais e reais!')

    else:
        print(f'Delta = {delta}\nEle vai ter duas raizes reais e distintas!')
