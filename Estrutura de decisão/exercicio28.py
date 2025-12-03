#  O Hipermercado Tabajara está com uma promoção de carnes que é imperdível. Confira:

# Filé duplo:
# até 5kg -> R$4.90 o kg
# acima de 5kg -> R$5.80 o kg

# Alcatra
# até 5kg -> 5.90 o kg
# acima de 5kg -> R$6.80 o kg

# Picanha
# até 5kg -> R$6,90 o kg
# acima de 5kg -> R$7.80 o kg

# Para atender a todos os clientes, cada cliente poderá levar apenas um dos tipos de carne da promoção, porém não há limites para a quantidade de carne por cliente. 
# Se compra for feita no cartão Tabajara o cliente receberá ainda um desconto de 5% sobre o total da compra. 
# Escreva um programa que peça o tipo e a quantidade de carne comprada pelo usuário e gere um cupom fiscal, contendo as informações da compra: 
# tipo e quantidade de carne, preço total, tipo de pagamento, valor do desconto e valor a pagar.

print(f'Olá, seja bem vindo ao Hipermercado Tabajara!\nConfira nossas promoções:')
print(f'F - filé duplo\nA - alcatra\nP - picanha')

tipoCarne = input("Informe o tipo de carne desejada: ").lower()
peso = float(input("Informe a quantidade de carne em kg: "))

if tipoCarne == "f":
    if peso >= 0 and peso <= 5:
        valorKg = 4.9
    else:
        valorKg = 5.8

elif tipoCarne == "a":
    if peso >= 0 and peso <= 5:
        valorKg = 5.9
    else:
        valorKg = 6.8

elif tipoCarne == "p":
    if peso >= 0 and peso <= 5:
        valorKg = 6.9
    else:
        valorKg = 7.8

else:
    print(f'\nTipo de carne inválido!')

valorTotal = valorKg * peso

pagCartao = input("O pagamento será no cartão tabajara?\nS-sim\nN-não\n").lower()

if pagCartao == "s":
    desconto = 0.05 * valorTotal
elif pagCartao == "n":
    desconto = 0
else:
    print(f'Resposta inválida!')

novoValor = valorTotal - desconto

print(f'\n--- Cupom fiscal ---')

if tipoCarne == "f":
    print(f'O tipo de carne é filé duplo')
elif tipoCarne == "a":
    print(f'O tipo de carne é alcatra')
else:
    print(f'O tipo de carne é picanha')

print(f'A quantidade em kg de {peso}Kg')
print(f'O valor total é de R${valorTotal:.2f}')

if pagCartao == "s":
    print(f'Pagamento no cartão tabajara? Sim')
else:
    print(f'Pagamento no cartão tabajara? Não')

print(f'Valor do desconto R${desconto:.2f}')
print(f'O valor com desconto é de R${novoValor:.2f}')