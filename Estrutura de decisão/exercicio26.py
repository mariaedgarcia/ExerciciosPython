# Um posto está vendendo combustíveis com a seguinte tabela de descontos:
# Álcool:
# • até 20 litros: desconto de 3% por litro
# • acima de 20 litros: desconto de 5% por litro

# Gasolina: 
# até 20 litros: desconto de 4% por litro 
# acima de 20 litros: desconto de 6% por litro

# Escreva um algoritmo que leia o número de litros vendidos, o tipo de combustível 
# (codificado da seguinte forma: A-álcool, G-gasolina), calcule e imprima o valor a ser pago 
# pelo cliente sabendo-se que o preço do litro da gasolina é R$ 2,50 o preço do litro do álcool é R$ 1,90.

print(f'--- Posto de Combustível ---')
print(f'Tipos de combustíveis:\nA-álcool\nG-gasolina')

combustivel = input("Informe o tipo de combustível utilizado: ").lower()
litros = float(input("Informe quantos litros foram usados: "))

valorGasolina = 2.5
valorAlcool = 1.9

if combustivel == "g":
    if litros > 0 and litros <= 20:
        valorDesconto = valorGasolina * 0.96
    elif litros > 20:
        valorDesconto = valorGasolina * 0.94
    else:
        print(f'Erro!')

    novoValor = valorDesconto * litros

elif combustivel == "a":
    if litros > 0 and litros <= 20:
        valorDesconto = valorAlcool * 0.97
    elif litros > 20:
        valorDesconto = valorAlcool * 0.95
    else:
        print(f'Erro!')
    novoValor = valorDesconto * litros

else:
    print(f'Tipo de combustível inválido!')
    exit()

print(f'O valor a ser pago é R${novoValor:.2f}')
