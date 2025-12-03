# Faça um programa que peça a temperatura em graus Fahrenheit, transforme e mostre a temperatura em graus Celsius. Fórmula: C = 5 * ((F-32) / 9)

tempF = float(input("Informe qual a temperatura em Fahrenheit "))

tempC = 5 * ((tempF - 32) / 9)

print(f'{tempF}°F equivale a {tempC}°C')