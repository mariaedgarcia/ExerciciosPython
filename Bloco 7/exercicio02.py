# Peça ao usuário para digitar uma cor. Se a cor for "vermelho", imprima "Cor quente". 
# Se for "azul", imprima "Cor fria". 
# Se for qualquer outra, imprima "Cor neutra ou desconhecida". (Requer input e condicionais if/elif/else).

cor = input("Digite uma cor: ")

if cor == "vermelho":
    print("É uma cor quente")

elif cor == "azul":
    print("É uma cor fria")

else:
    print("É uma cor neutra ou desconhecida")