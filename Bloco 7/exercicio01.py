# Peça ao usuário o seu ano de nascimento. Calcule a idade (assumindo o ano atual como 2025) e, 
# se a idade for maior que 65, imprima "Você já pode se aposentar".

ano_nasc = input("Qual o seu ano de nascimento? ")

idade = 2025 - int(ano_nasc) 

print("Você tem", idade, "anos")

if idade > 65:
    print("Você já pode se aposentar :)")

else:
    print("Você ainda precisa trabalhar :(")