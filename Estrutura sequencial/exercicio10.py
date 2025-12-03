# Faça um programa que peça a temperatura em graus Celsius, transforme e mostre em graus Fahrenheit. Fórmula: F = (C * 9/5) + 32

tempC = float(input("Informe a temperatura em celsius "))

tempF = (tempC * 9 / 5) + 32

print(f'{tempC}°C equivale a {tempF}°F')