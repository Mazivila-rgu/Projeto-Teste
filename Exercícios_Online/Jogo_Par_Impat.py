from time import sleep
from random import randint
def cabeca(texto : str):
  print("="*30)
  print("{}".format(texto).upper())
  print("="*30)

def processo():
  print("Analizando")
  
  for a in range(0, 3):
    sleep(0.5)
    print("...")
  print("\nVoce escolheu {} \nComputador escolheu {} \n Total é {}".format(humanchoise, computerchoise, total))
    

vitoria = derota = 0

while True:
  cabeca("vamos jogar par ou impar")
  humanchoise = int(input("Digite o numero(0. Termina):"))
  computerchoise = randint(1,10)
  total = humanchoise + computerchoise
  if humanchoise == 0:
    break

  while True:
    escolha = str(input("Par ou Impar? [P/I]")).upper()
    
    
    if escolha == "P":
      processo()
      if total % 2 == 0:
        cabeca("você ganhou")
        vitoria += 1
      else:
        derota += 1
        cabeca("você perdeu")
      sleep(3)
      break
    elif escolha == "I":
      processo()
      if total % 2 != 0:
        cabeca("você ganhou")
        vitoria += 1
      else:
        derota += 1
        cabeca("você perdeu")
      sleep(3)
      break
    else:
      print("Carecter invalido", end=" ")
      continue


cabeca("você terminou o com \n{} vitorias e {} derotas".format(vitoria, derota))