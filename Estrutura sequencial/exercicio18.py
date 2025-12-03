# Faça um programa que peça o tamanho de um arquivo para download (em MB) e a velocidade de um link de Internet (em Mbps), 
# calcule e informe o tempo aproximado de download do arquivo usando este link (em minutos).

tamArquivoMb = float(input("Informe o tamanho do arquivo em MB: "))
velInternet = float(input("Informe a velocidade de um link de internet em Mbps: "))

tamArquivoBits = tamArquivoMb * 8
tempoSeg = tamArquivoBits / velInternet
tempoMin = tempoSeg / 60

print(f'\nO tempo necessário para realizar o download é de {tempoMin} minutos')