# Faça um programa que pergunte em que turno você estuda. Peça para digitar:
# M - Matutino
# V - Vespertino
# N - Noturno.
# Imprima a mensagem "Bom Dia!", "Boa Tarde!" ou "Boa Noite!" ou "Valor Inválido!", conforme o caso.

print("M - Matutino")
print("V - Vespertino")
print("N - Noturno")

turno = input("Qual turno você estuda? ").lower()

if turno == "m":
    print(f'Bom Dia!')
elif turno == "v":
    print(f'Boa Tarde!')
elif turno == "n":
    print(f'Boa noite!')
else:
    print(f'Valor inválido!')
