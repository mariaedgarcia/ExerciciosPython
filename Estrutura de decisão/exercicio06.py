# Faça um programa que leia três números e mostre o maior deles

n1 = float(input("Digite um 1° número: "))
n2 = float(input("Digite um 2° número: "))
n3 = float(input("Digite um 3° número: "))

if n1 > n2 and n1 > n3:
    print(f'O {n1} é maior que {n2} e {n3}')

elif n2 > n1 and n2 > n3:
    print(f'O {n2} é maior que {n1} e {n3}')

else:
    print(f'O {n3} é maior que {n1} e {n2}')