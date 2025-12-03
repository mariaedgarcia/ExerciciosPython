# Faça um programa para leitura de três notas parciais de um aluno. O programa deve calcular a média alcançada por aluno e presentar:
# • A mensagem "Aprovado", se a média for maior ou igual a 7, com a respectiva média alcançada;
# • A mensagem "Reprovado", se a média for menor do que 7, com a respectiva média alcançada;
# • A mensagem "Aprovado com Distinção", se a média for igual a 10.

n1 = float(input("Informe a 1° nota: "))
n2 = float(input("Informe a 2° nota: "))
n3 = float(input("Informe a 3° nota: "))

media = (n1 + n2 + n3) / 3

if media >= 0 and media <= 10:
    if media >= 7 and media < 10:
        print(f'\nSituação: aprovado\nMédia: {media}')

    elif media < 7:
        print(f'\nSituação: reprovado\nMédia: {media}')

    elif media == 10:
        print(f'\nSituação: aprovado com distinção\nMédia: {media}')

else: 
    print(f'\nValor inválido!')