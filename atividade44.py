# Tabuada Automática
# Peça um número e exiba a tabuada de 1 a 10 usando for.
numero = int(input("digite um numero para obter a tabuada: "))

print(f"tabuada do {numero}:")
for i in range(1, 11):
    resultado = numero * i
    print(f"{numero} x {i} = {resultado}")