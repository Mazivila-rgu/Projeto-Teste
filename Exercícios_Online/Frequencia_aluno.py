"""
Resumo simples:

O programa:

1. Pede o nome e a média de cada aluno.
2. Se a média for 14 ou mais, fica 'Dispensado',
   se a média for 10 ou mais, fica `Aprovado` e 
   se for menos, `Reprovado`.
3. Guarda cada aluno na lista `turma`.
4. Pergunta se queres adicionar mais alguém (`S/N`).
5. No fim, mostra todos os alunos, a quantidade total aluno registados.
6. Localiza um aluno pelo índice e imprimir os seus dados.

Por adicionar:
1. Limetes minimo e maximo de média
2. Alterar busca por índice por busca por nome do aluno 
3. Adicionar uma base de dados

Aprendizados:
1. Se prente mostrar quantas termos existem numa lista,
   ao em vez do cont usamos o len(), economiza linhas
2. Usar literais Keys pois sao reutilizaveis

"""



aluno = {}
turma = []
#cont = 0 quatidade de alunos
while True:
  print("Alunos ja adicionados ({})".format(len(turma)))
  aluno['nome'] = str(input("Nome do aluno")).upper()
  aluno['media'] = int(input("Media do {}:".format(aluno["nome"])))

  if aluno['media'] >= 14:
    aluno['situacao'] = 'Dispensado'
  elif aluno['media'] >= 10:
    aluno['situacao'] = 'Aprovado'
  else:
    aluno['situacao'] = 'Reprovado'
      
  #cont += 1
  turma.append(aluno.copy())
  opcao = " "
  tenta = 0
  while opcao not in "SN":
    opcao = str(input("Mas alguem por adicionar?[S/N]")).upper()
    
    if opcao not in "SN":
      tenta += 1
      print("Ivalido pela {}º vez!".format(tenta), end=" ")

  if opcao == "N":
    break


for aluno in turma:
    #print("Nome:", aluno['nome'])
    #print("Media:", aluno['media'])
    #print("Situacao:", aluno['situacao'])
    #print("-"*30)

    for k, v in aluno.items():
      print(f"{k}: {v}")
print(len(turma))


num = int(input("localizar por indice:"))
for k, v in turma[num-1].items():
  print(f"{k}: {v}")