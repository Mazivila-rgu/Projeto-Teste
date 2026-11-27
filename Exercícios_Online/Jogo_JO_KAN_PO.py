import random
import time

itens = ("Pendra", "Papel", "Tesoura")
print("=" *36)
print("{:=^41}".format(" Jogo Pedra, Papel ou Tesoura? "))
print("""
0. Pedra
1. Papel
2. Tesoura
""")
human_coise = int(input("Qual é a sua opção?"))
computer_coise = random.randint(1,3)
if human_coise <=2:
  print("JO")
  time.sleep(1)
  print("KAN")
  time.sleep(1)
  print("PO")
  time.sleep(1)

  print("=" *36)
  if human_coise == computer_coise:
    print("Impante")
  elif human_coise == 0 and computer_coise == 1:
    print("O Jogador Perdeu")
  elif human_coise == 1 and computer_coise == 2:
    print("O Jogador Perdeu")
  elif human_coise == 2 and computer_coise == 0:
    print("O Jogador Perdeu")
  elif human_coise == 1 and computer_coise == 0:
    print("O Jogador Ganhou")
  elif human_coise == 2 and computer_coise == 1:
    print("O Jogador Ganhou")
  elif human_coise == 0 and computer_coise == 2:
    print("O Jogador Ganhou")
  else:
    print("A opção não existe")

  print("""Jogador escolheu {}
Computador escocheu {}""".format(itens[human_coise ],itens[computer_coise]))
  print("=" *36)
else:
  print("=" *36)
  print("A opção não existe, tente novamente")
  print("=" *36)