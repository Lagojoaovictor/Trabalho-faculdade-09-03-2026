# João Lago e Guilherme Matheus
# Data 09/03/2026
# UMC
# Salário final do trabalhador horista
import os
linha = "-" * 40
tit = "Salário final do trabalhador horista"
# Entrada de dados
print(linha)
print(tit)
print(linha)
HNOR = float(input("Entre com o número de horas normais: "))
VH = float(input("Entre com o valor da hora trabalhada: "))
HEX = float(input("Entre com o número de horas extras: "))
HEP = float(input("Entre com o percentual da hora extra (%): "))
INSS = float(input("Entre com o percentual do INSS (%): "))
# Processamento
SN = HNOR * VH
VHE = VH + (VH * HEP / 100)
THE = HEX * VHE
SB = SN + THE
DINSS = SB * INSS / 100
SF = SB - DINSS
# Saída
os.system("cls" if os.name == "nt" else "clear")
print(linha)
print(tit)
print(linha)
print("Número de horas normais:", HNOR)
print("Valor da hora trabalhada:", VH)
print("Horas extras:", HEX)
print("Valor da hora extra:", VHE)
print("Salário normal:", SN)
print("Total hora extra:", THE)
print("Salário bruto:", SB)
print("Desconto do INSS:", DINSS)
print("Salário final:", SF)