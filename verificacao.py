#Digite algo: Olá gente
#O tipo primitivo desse valor é <class 'str'>
#É um número? False
#É alfabético? True
#Está em maiúsculas? False
#Está capitalizada? True

a = input('Digite algo: ')
print("O seu tipo primitivo é", type(a))
print("É composto por números?", a.isnumeric())
print("É composto por letras?", a.isalpha())
print("Está em apenas letras maiúsculas?", a.islower())
print("A 1° letra é maiúscula?", a.istitle())
print("Começa com a letra A?", a.startswith("a"))
print("Termina com a letra O?", a.endswith("o"))
print("Quantos caracteres possui?", len(a))