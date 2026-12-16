"""
Resumo simples:

O programa:

1. Pede números ao utilizador e guarda numa lista, sem repetir.
2. Não permite terminar com menos de 2 elementos na lista.
3. No fim, mostra o maior e o menor número digitados.
4. Mostra também as posições onde o maior e o menor aparecem.

Aprendizados:
1. Para todo o *print* que termina por *, end=" "* coloque um coloqueum *print(" ")* por preucaocao


Por adicionar:
1. Colocar um menu com lista, tupla e dicionários 
2. Adicionar tupla e dicionários 
3. No final criar um programa que mescle os 3"""



listnum = []


while True:
  opcao = " "
  
  num = int(input("Digite o numero: "))
  if num not in listnum:
    listnum.append(num)
    while opcao not in "SN":
      opcao = str(input("Quer adicionar outro numero? [N/S]")).upper()
  
    if opcao == "N" and len(listnum) <= 1:
      print(f"A lista tem apenas {len(listnum)} elementos \nPrecisa de pelomenos 2 elementos para terminar!")
      continue
    elif opcao == "N" and len(listnum) > 1:
      break
  else:
    print(f"O numero ja existe {num}")
    
  


maior = menor = listnum[0]
for i in listnum:
  if i >= maior:
    maior = i
  elif i <= menor:
    menor = i 

print("Maior numero é {} na ordem ".format(maior), end=" ")
for ind, val in enumerate(listnum):
  if val == maior:
    print(f"{ind}..", end=" ")
print(" ")
print("Menor numero é {} na ordem ".format(menor), end=" ")
for ind, val in enumerate(listnum):
  if val == menor:
    print(f"{ind}..", end=" ")
print(" ")
