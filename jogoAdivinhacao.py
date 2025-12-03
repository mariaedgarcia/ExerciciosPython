import random

numero = random.randint(1, 50)

print("Bem-vindo(a) ao Jogo da Adivinhação")
print("Tente adivinhar o número entre 1 e 50")

qtde_tentativas = 0 

while True:

    qtde_tentativas = qtde_tentativas + 1
    palpite = int(input("Seu palpite: ")) 

    if palpite < numero:
        print("Muito baixo! Tente um número maior")

    elif palpite > numero:
        print("Muito alto! Tente um número menor")
    
    else:
        print("Parabéns! Você acertou o número", numero, "em", qtde_tentativas, "tentativas!")

        jogarDnv = input("Deseja jogar novamente? (s/n): ")
        if jogarDnv == "s":
            print("Jogando Novamente")
            qtde_tentativas = 0
            numero = random.randint(1, 50)
            
        else: 
            print("Fim de Jogo")
            break