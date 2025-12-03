# Peça ao usuário para digitar sua altura. Se a altura for maior que 1.70, imprima "Você é alta", 
# senão, imprima "Você é de altura mediana".

altura = input("Informe sua altura: ")

if float(altura) > 1.70:
    print("Você é alta")

else:
    print("Você é de altura mediana")