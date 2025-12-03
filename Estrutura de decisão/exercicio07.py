# Faça um programa que leia três números e mostre o maior e o menor deles

n1 = float(input("Digite um 1° número: "))
n2 = float(input("Digite um 2° número: "))
n3 = float(input("Digite um 3° número: "))

# Verificando se tem igualdade entre algum deles
if n1 == n2 == n3 or n1 == n2 or n1 == n3 or n2 == n3:
    print(f'\nExistem números de valores iguais!')

elif n1 > n2 and n1 > n3:
    print(f'\nO maior número é o {n1}')
    
    if n2 < n3:
        print(f'E o menor número é o {n2}')
    else:
        print(f'E o menor número é o {n3}') 

elif n2 > n1 and n2 > n3:
    print(f'\nO maior número é o {n2}')

    if n1 < n3:
        print(f'E o menor número é o {n1}')
    else:
        print(f'E o menor número é o {n3}')

else:
    print(f'\nO maior número é o {n3}')

    if n1 < n2:
        print(f'E o menor número é o {n1}')
    else:
        print(f'E o menor número é o {n2}')