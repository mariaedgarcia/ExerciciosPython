# Peça ao usuário para digitar um número. Verifique se ele é positivo e imprima a mensagem correspondente. (pesquise sobre float)

numero = input("Digite um número: ")

if float(numero) > 0:
    print("O número", numero, "é positivo")

elif float(numero) == 0:
    print("O número", numero, "é neutro")

else:
    print("O número", numero, "é negativo")