"""
Resumo simples:

O programa:

1. Pede quantos jogadores são.
2. Para cada jogador, sorteia um número de 1 a 10 com `random.randint`.
3. Guarda cada jogador como dicionário (nome e número sorteado)
   na lista `jogador`, usando `.copy()`.
4. No fim, mostra todos os jogadores e os seus números sorteados.

Por adicionar:
1. Mostrar a ordem dos jogadores. Ex: por ordem do maior número sorteado.
2. Transformar em um jogo de azar completo.
   2.1. Cada jogador começa com 100 fichas, aposta um valor
       (sem apostar mais do que o saldo que tem) e escolhe
       um palpite de 1 a 10.
        2.1.1. O programa sorteia um número vencedor de 1 a 10 por ronda.
        2.1.2. Quem acertar ganha 5x a aposta; quem errar perde a aposta.
        2.1.3. Quem ficar com saldo 0 fica fora do jogo.
        2.1.4. No fim de cada ronda, mostrar a classificação por ordem
               do maior saldo e perguntar se querem jogar
               mais uma ronda (S/N).
        2.1.5. No fim do jogo, mostrar a classificação final
               e declarar o vencedor com mais fichas.

Aprendizados:
1. Uma função com ou sem parâmetro deve ter "( )". Ex: .copy( )

"""

import random


numsort = dict()
jogador = list()
cont = t = 0
while True:
  cont = int(input("Quantos jogadores:"))
  while t != cont:
    t += 1
    numsort["Nome:"] = "Jogador {}".format(t)
    numsort["Numero sorteado"] = random.randint(1,10)
    jogador.append(numsort.copy())

  if t == cont:
    break
    

for numsort in jogador:
  print("-"*30)
  for k, v in numsort.items():
    print(f"{k} {v}\n")
  


