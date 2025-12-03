# Faça um programa que verifique se uma letra digitada é vogal ou consoante.

letra = input("Digite uma letra: ").lower()

if letra.isalpha():
    if letra == "a" or letra == "e" or letra == "i" or letra == "o" or letra == "u":
        print(f'A letra {letra} é uma vogal')
    else:
        print(f'A letra {letra} é uma consoante')

else: 
    print(f'Dããããããããr isso não é uma letra')