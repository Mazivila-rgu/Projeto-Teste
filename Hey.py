opcao = "S"
cont = 0
#while opcao != "N":
num = int(input("Digite o numero"))
maior = menor = num
while opcao == "S":
  cont += 1

  if num > maior:
    maior = num
  elif num < menor:
    menor = num
  opcao = str(input("Deseja continuar?").upper())
  if opcao == "S":
    num = int(input("Digite um novo numero"))
print(maior)
print(menor)