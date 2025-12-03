# Faça um programa que faça 5 perguntas para uma pessoa sobre um crime. As perguntas são:
# • "Telefonou para a vítima?"
# • "Esteve no local do crime?"
# • "Mora perto da vítima?"
# • "Devia para a vítima?"
# • "Já trabalhou com a vítima?" 
# O programa deve no final emitir uma classificação sobre a participação da pessoa no crime. 
# Se a pessoa responder positivamente a 2 questões ela deve ser classificada como "Suspeita", 
# entre 3 e 4 como "Cúmplice" e 5 como "Assassino". Caso contrário, ele será classificado como "Inocente"

print(f'Vamos descobrir sua classificação no crime?!\n')
print(f'Responda apenas com sim ou não ')

pergunta1 = input("Telefonou para a vítima? ").lower()
pergunta2 = input("Esteve no local do crime? ").lower()
pergunta3 = input("Mora perto da vítima? ").lower()
pergunta4 = input("Devia para a vítima? ").lower()
pergunta5 = input("Já trabalhou com a vítima? ").lower()

resposta = 0

# pergunta 1
if pergunta1 == "sim":
    resposta += 1
elif pergunta1 != "não":
    print(f'Resposta inválida!')

# pergunta 2
if pergunta2 == "sim":
    resposta += 1
elif pergunta2 != "não":
    print(f'Resposta inválida!')

# pergunta 3
if pergunta3 == "sim":
    resposta += 1
elif pergunta3 != "não":
    print(f'Resposta inválida!')

# pergunta 4
if pergunta4 == "sim":
    resposta += 1
elif pergunta4 != "não":
   print(f'Resposta inválida!')

# pergunta 5
if pergunta5 == "sim":
    resposta += 1
elif pergunta5 != "não":
    print(f'Resposta inválida!')
    
if resposta >= 0 and resposta <=5:

    if resposta == 2:
        print(f'\nClassificação: Suspeito')

    elif resposta >= 3 and resposta <= 4:
        print(f'\nClassificação: Cúmplice')

    elif resposta == 5:
        print(f'\nClassificação: Assasino')

    else:
        print(f'\nClassificação: Inocente')

else:
    print(f'\nErro')