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
