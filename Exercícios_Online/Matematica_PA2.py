


a1 = int(input("Qual é o primeiro termo?"))
razao = int(input("Qual é a razão?"))
mtermo = 10
cont = 0

"""for i in range(0, 10):
  cont += 1
  a1 += razao
  print("{}".format(a1), end="")
  if i+1 < 10:
    print(" => ", end="")
  else:
    print(" => Pausa")"""
    


while mtermo != 0:
  for i in range(0, mtermo):
    cont += 1
    a1 += razao
    print("{}".format(a1), end="")
    if i+1 < mtermo:
      print(" => ", end="")
    else:
      print(" => Pausa")
  mtermo = int(input("Quantos termos a mais deseja mostrar?"))
    
print("Foi mostrado um total de {} termos".format(cont))