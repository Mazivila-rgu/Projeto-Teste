print("="*30)
print("{:^48}".format("Progreção Aritimetica"))
print("="*30)

import time
lista = []

opcao = int(input("""Esolha a estrura de repiticao:
1. While
2. for
Opção:"""))
if opcao == 1:
  print("="*30)
  print("{: ^60}".format("Repetição com While"))
  print("="*30)
  an = int(input("Qual é o termo da primeira ordem?"))
  #lista.append(an)
  
  razao = int(input("Qual é a razão?"))
  cont = 0
  while cont != 10:
    #an = an + razao, #o contador devera começar por 1
    cont +=1
    lista.append(an)
    print(an, end="")
    if cont <10: print(", ", end=" Fim")
    an = an + razao # o contador devera começar por 0
  time.sleep(1)
  print("""Ocoreram {} repetições
  Os primeiros 10 elementos da PA sao 
  {} 
  totalizando {} elementos""".format(cont,lista, len(lista)))
  

elif opcao == 2:
  print("="*30)
  print("{: ^60}".format("Repetição com for"))
  print("="*30)
  an = int(input("Qual é o termo da primeira ordem?"))
  lista.append(an)
  
  razao = int(input("Qual é a razão?"))
  cont = 1
  for i in range(1, 10):
    an = an + razao
    cont +=1
    lista.append(an)
  time.sleep(1)
  print("""Ocoreram {} repetições
  Os primeiros 10 elementos da PA sao 
  {} 
  totalizando {} elementos""".format(cont,lista, len(lista)))
