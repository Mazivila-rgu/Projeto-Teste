
idadetotal = 0
maior = 0
mulheres = 0
idade = 0
homemvelho = 0
b = 0
opcao = " "
while True:
  b += 1
  print("{}ª Pessoa".format(b))
  nome = input("Qual é o nome:")
  idade = int(input("Digite a idade:"))
  sexo = input("Sexo:[M/F]").upper()

  idadetotal += idade

  if (idade > maior) and (sexo == "M"):
    maior = idade
    homemvelho = nome

  if sexo == "F" and idade < 18:
    mulheres += 1
  while opcao not in "NS":
    opcao = str(input("Deseja continuar? [S/N]"))
  if opcao == "N":
    break
idademedia = idadetotal / b
print("""O home mais velho é {}
A idade media é {}
O total de mulheres novas é {}""".format(homemvelho,idademedia,mulheres))
    
  