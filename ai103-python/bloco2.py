import sys
sys.stdout.reconfigure(encoding='utf-8')

nome = "Atlas"
versao = 3
temperatura = 0.7
ativo = True

print(type(nome), type(versao), type(temperatura), type(ativo))
print(f"Agente {nome} V{versao} | temperatura={temperatura} | ativo={ativo}")

frase = " Python é a linguagem da IA "

print(frase.strip())
print(frase.strip().upper())
print(frase.strip().lower())
print(frase.strip().title())
print(frase.replace("Python", "Java"))
print(len(frase.strip()))

palavra = "Foundry"
print(palavra[0])
print(palavra[-1])
print(palavra[0:4])
print(palavra[::-1])

prompt = "Resuma este texto em três tópicos"

palavra = prompt.split()
print(len(palavra), palavra)


