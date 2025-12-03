# Faça um programa que peça um número e informe se o número é inteiro ou decimal. Dica: utilize uma função de arredondamento.

num = float(input("Digite um número: "))

# a função round é quem arredonda p/ o valor mais próximo, nesse caso vai aproximar para o num inteiro +próx
arredondaNumero = round(num)

if num == arredondaNumero:
    print(f'O número é inteiro')

else:
    print(f'O número é decimal')