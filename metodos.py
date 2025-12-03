# Monte uma lista com pelo menos 5 métodos do Python e escreva o que cada um faz.
# Compartilhe sua lista com as colegas para trocar conhecimento!
# Dica: explore outros além dos vistos até aqui

# Fazendo cópias
lista = ['unha', 'cabelo', 'look', 'sandália']
x = lista.copy()
print(x)

# Removendo item da lista
lista = ['unha', 'cabelo', 'look', 'sandália']
lista.remove("unha")
print(lista)

# Adicionando coisa em um lugar específico
lista = ['unha', 'cabelo', 'look', 'sandália']
lista.insert(2, "esmalte")
print(lista)

# Unindo dois conjuntos
a = {"sol", "praia", "bronzeador"}
b = {"chuva", "casa", "cobertor"}
a.update(b)
print(a)

# Mostrando a posição de um número
thistuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5) 
numeros = thistuple.index(8) 
print(numeros)

