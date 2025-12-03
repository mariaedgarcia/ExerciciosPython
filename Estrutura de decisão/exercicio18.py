# Faça um programa que peça uma data no formato dd/mm/aaaa e determine se a mesma é uma data válida

data = input("Informe uma data: ")

# fazendo a separação em partes com a /
diaDigitado, mesDigitado, anoDigitado = data.split("/")

dia = int(diaDigitado)
mes = int(mesDigitado)
ano = int(anoDigitado)

if ano > 0:
    if mes >= 1 and mes <= 12:
        # janeiro
        if mes == 1:
            if dia > 0 and dia <= 31:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')
        
        # fevereiro
        if mes == 2:
            if dia > 0 and dia <= 28:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # março
        if mes == 3:
            if dia > 0 and dia <= 31:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # abril
        if mes == 4:
            if dia > 0 and dia <= 30:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # maio
        if mes == 5:
            if dia > 0 and dia <= 31:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # junho
        if mes == 6:
            if dia > 0 and dia <= 30:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # julho
        if mes == 7:
            if dia > 0 and dia <= 31:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # agosto
        if mes == 8:
            if dia > 0 and dia <= 31:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # setembro
        if mes == 9:
            if dia > 0 and dia <= 30:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # outubro
        if mes == 10:
            if dia > 0 and dia <= 31:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # novembro
        if mes == 11:
            if dia > 0 and dia <= 30:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

        # dezembro:
        if mes == 12:
            if dia > 0 and dia <= 31:
                print(f'É uma data válida')
            else:
                print(f'É uma data inválida')

    else:
        print(f'Mês inválido')
else:
    print(f'Ano inválido')