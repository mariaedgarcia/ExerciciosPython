# Faça um programa para a leitura de duas notas parciais de um aluno. O programa deve calcular a média alcançada por aluno e apresentar:
# A mensagem "Aprovado", se a média alcançada for maior ou igual a sete;
# A mensagem "Reprovado", se a média for menor do que sete;
# A mensagem "Aprovado com Distinção", se a média for igual a dez.

nota1 = float(input("Digite a 1° nota: "))
nota2 = float(input("Digite a 2° nota: "))

media = (nota1 + nota2) / 2
print(f'\nA média foi de {media}')

if media == 10:
    print(f'Aprovado com distinção')

elif media >= 7:
    print(f'Aprovado')

else:
    print(f'Reprovado')