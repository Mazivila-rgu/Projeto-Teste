opcao = " "
cont = 1

num = int(input("Digite o numero"))
maior = menor = num
#while True:
  #opcao = " "
  #cont += 1

while opcao not in "SN":
  if num > maior:
    maior = num
  elif num < menor:
    menor = num
  
  opcao = str(input("Deseja continuar?").upper())
  if opcao == "S":
    num = int(input("Digite um novo numero"))
    opcao = " "
    cont += 1

 # if opcao == "N":
  #  break

print("Dos {} numeros digitados: \nO maior é {} \nO menor é {}".format(cont, maior, menor))