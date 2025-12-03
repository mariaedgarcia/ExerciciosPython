# Faça um programa que peça um número correspondente a um determinado ano e em seguida informe se este ano é ou não bissexto.

# Divisível por 4 e não por 100 ✅ Bissexto
# Divisível por 4 e por 100, mas não por 400 ❌ Bissexto
# Divisível por 400 ✅ Bissexto

ano = int(input("Informe um ano: "))

print(f'Ah, legal! Agora vamos descobrir se {ano} é um ano bissexto :)\n')

if ano % 400 == 0:
    print(f'{ano} é bissexto! Pois é divisível por 400')

elif ano % 100 == 0:
    print(f'{ano} NÃO é bissexto! Pois é divisível por 100, mas não por 400.')

elif ano % 4 == 0:
    print(f'{ano} é bissexto! Pois é divisível por 4 e não por 100.')

else:
    print(f'{ano} NÃO é bissexto! Pois não é divisível por 4.')