import sys
sys.stdout.reconfigure(encoding='utf-8')

valor_texto = input ("Quanto você tem em dólar? US$ ")

print(type(valor_texto))

print("10" + "5")
print(int("10") + int("5"))

dolar = float(valor_texto)

cotacao = float(input("Cotação do dólar hoje: R$"))

reais = dolar * cotacao

print(f"US$ {dolar:.2f} = R$ {reais:.2f}")

print(f"Arredondado: R$ {round(reais)}")

print(int(7.9))
print(str(2026) + " é o ano")
print("A" , "B", "C", sep=" | ", end="!\n")
