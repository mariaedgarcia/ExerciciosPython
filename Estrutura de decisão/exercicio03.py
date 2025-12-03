# Faça um programa que verifique se uma letra digitada é "F" ou "M". Conforme a letra escrever:
# F – Feminino
# M - Masculino
# Sexo Inválido.

letra = input("Digite uma letra: ").lower()

if letra == "f":
    print(f'F - Feminino')

elif letra == "m":
    print(f'M - Masculino')

else:
    print(f'Sexo inválido')