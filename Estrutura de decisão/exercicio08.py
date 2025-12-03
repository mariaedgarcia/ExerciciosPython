# Faça um programa que pergunte o preço de três produtos e informe qual produto você deve comprar, sabendo que a decisão é sempre pelo mais barato:

valorP1 = float(input("Informe o valor do 1° produto: R$ "))
valorP2 = float(input("Informe o valor do 2° produto: R$ "))
valorP3 = float(input("Informe o valor do 3° produto: R$ ")) 

if valorP1 == valorP2 == valorP3:
    print(f'Os três produtos apresentam o mesmo valor! Seja feliz e faça sua escolha :)')

elif valorP1 == valorP2:
    if valorP1 < valorP3:
        print(f'O produto 1 e 2 apresentam o mesmo valor e são os mais baratos -> R${valorP1}')
    else:
        print(f'O produto 3 é o mais em conta -> R${valorP3}')    

elif valorP1 == valorP3:
    if valorP1 < valorP2:
        print(f'O produto 1 e 3 apresentam o mesmo valor e são os mais baratos -> R${valorP1}')
    else:
        print(f'O produto 2 é o mais em conta -> R${valorP2}')

elif valorP2 == valorP3:
    if valorP2 < valorP1:
        print(f'O produto 2 e 3 apresentam o mesmo valor e são os mais baratos -> R${valorP2}')
    else:
        print(f'O produto 1 é o mais em conta -> R${valorP1}')

elif valorP1 < valorP2 and valorP1 < valorP3:
    print(f'O valor mais em conta é o do produto 1 -> R${valorP1}')

elif valorP2 < valorP1 and valorP2 < valorP3:
    print(f'O valor mais em conta é o do produto 2 -> R${valorP2}')

else:
    print(f'O valor mais em conta é o do produto 3 -> R${valorP3}')