# Uma fruteira está vendendo frutas com a seguinte tabela de preços:

# morango:
# até 5kg -> $2,50 o kg
# acima de 5kg -> $2,20 o kg

# maçã:
# até 5kg -> $1,80 o kg
# acima de 5kg -> $1,50 o kg

# Se o cliente comprar mais de 8 Kg em frutas ou o valor total da compra ultrapassar R$ 25,00, receberá ainda um desconto de 10% sobre este total. 
# Escreva um algoritmo para ler a quantidade (em Kg) de morangos e a quantidade (em Kg) de maças adquiridas e escreva o valor a ser pago pelo cliente.

print(f'Olá, seja bem vindo a fruteira')
print(f'Segue nossas opções de frutas: \nMmorango \nMaçã \n\nE é isso, sem reclamar :)')

qtdeMorango = float(input("Infrome a quantidade de morango em kg: "))
qtdeMaca = float(input("Infrome a quantidade de maçã em kg: "))

if qtdeMorango <=5:
    kgMorango = 2.5
else:
    kgMorango = 2.2

valorMorango = kgMorango * qtdeMorango

if qtdeMaca <= 5:
    kgMaca = 1.8
else:
    kgMaca = 1.5

valorMaca = kgMaca * qtdeMaca

pesoTotal = qtdeMorango + qtdeMaca
valorTotal = valorMorango + valorMaca

if pesoTotal > 8 or valorTotal > 25:
    novoTotal = valorTotal * 0.9
    print(f'\nVocê recebeu o desconto de 10% na sua compra de R${valorTotal:.2f}\nO valor com desconto é de R${novoTotal:.2f}')
else:
    print(f'\nO valor da sua compra é de R${valorTotal:.2f}')