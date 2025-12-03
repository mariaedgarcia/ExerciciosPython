# Faça um programa que leia três números e mostre-os em ordem decrescente:

n1 = float(input("Digite o 1° número: "))
n2 = float(input("Digite o 2° número: "))
n3 = float(input("Digite o 3° número: "))

if n1 == n2 == n3:
    print(f'Todos os números são iguais')

elif n1 == n2:
    if n1 > n3:
        print(f'{n1} = {n2} > {n3}')
    else:
        print(f'{n3} > {n1} = {n2}')

elif n1 == n3:
    if n1 > n2:
        print(f'{n1} = {n3} > {n2}')
    else:
        print(f'{n2} > {n1} = {n3}')

elif n2 ==  n3:
    if n2 > n1:
        print(f'{n2} = {n3} > {n1}')
    else:
        print(f'{n1} > {n2} = {n3}')

# se o n1 for o maior de todos
elif n1 > n2 and n1 > n3:
    if n2 > n3:
        print(f'{n1} > {n2} > {n3}')
    else:
        print(f'{n1} > {n3} > {n2}')

# se o n2 for o maior de todos
elif n2 > n1 and n2 > n3:
    if n1 > n3:
        print(f'{n2} > {n1} > {n3}')
    else:
        print(f'{n2} > {n3} > {n1}')

# se o n3 for o maior de tods
else:
    if n1 > n2:
        print(f'{n3} > {n1} > {n2}')
    else:
        print(f'{n3} > {n2} > {n1}')