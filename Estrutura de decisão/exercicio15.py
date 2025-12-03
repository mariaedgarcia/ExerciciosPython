# Faça um programa que peça os 3 lados de um triângulo. O programa deverá informar se os valores podem ser um triângulo. 
# Indique, caso os lados formem um triângulo, se o mesmo é: equilátero, isósceles ou escaleno. Dicas:
# Três lados formam um triângulo quando a soma de quaisquer dois lados for maior que o terceiro;
# Triângulo Equilátero: três lados iguais;
# Triângulo Isósceles: quaisquer dois lados iguais;
# Triângulo Escaleno: três lados diferentes;

lado1 = float(input("Infome a medida do 1° lado: "))
lado2 = float(input("Infome a medida do 2° lado: "))
lado3 = float(input("Infome a medida do 3° lado: "))

if lado1 + lado2 > lado3 and lado1 + lado3 > lado2 and lado2 + lado3 > lado1:
    print(f'\nÉ um triângulo! Agora vamos descobrir o seu tipo :)')

    if lado1 == lado2 == lado3:
        print(f'Ele é um triângulo equilátero!')

    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print(f'Ele é um triângulo isóceles!')

    else:
        print(f'Ele é um triângulo escaleno!')

else:
    print(f'\nNão é possível formar um triângulo com essas medidas!')