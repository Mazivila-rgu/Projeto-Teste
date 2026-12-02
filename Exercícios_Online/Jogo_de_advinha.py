

import time
import random

print("Tente adivinhar qual numero o computador escolheu")
compcoise = random.randint(1,10)
humancoise = int(input("Adivinha qual é o numero(1-10)"))

while compcoise != humancoise:
  print(humancoise)
  print("Processando...")
  time.sleep(1)
  if compcoise < humancoise:
    print("Menos! Tente novamente.")
  elif compcoise > humancoise:
    print("Mais! Tente novamente.")
  humancoise = int(input("Adivinha qual é o numero"))
    
print("Parabens!! O numero {} foi o sorteado pelo computador".format(compcoise))



