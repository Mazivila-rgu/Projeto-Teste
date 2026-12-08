aluno = {}
turma = []
while True:
  aluno["nome"] = str(input("Nome do aluno")).upper()
  aluno["media"] = int(input("Media do {}:".format(aluno["nome"])))
  
  turma.append(aluno.copy())
  opcao = " "
  while opcao not in "SN":
    opcao = str(input("Mas alguem por adicionar?[S/N]")).upper()
    if opcao not in "SN":
      print("Ivalido!", end=" ")



  
  if opcao == "N":
    break

for aluno in turma:
  print("O aluno: ")
  for k, v in aluno.items():
    if aluno["media"] >= 14:
      print( k, " = ", v)
  