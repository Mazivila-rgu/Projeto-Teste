soma = 0
cont = 0
for i in range(1, 501, 2): #Retorna numeros impares
  if (i % 3) == 0: #Retorna multiplus de 3 dos retornados pelo for
    soma = soma + i #Soma os numeros que o if retorna
    cont += 1 #Contador
    print(i)
print(soma)
print(cont)

for i in range(1, 13):
  print("="*10)
  for a in range(1, 13):
    result = i * a
    print(f"{i} x {a} = {result}")

import time
cont = 0
c = 11
while c != 0:
  c-=1
  print(c)
  time.sleep(0.5)
  cont+=1
print("The end!")
print(cont)

soma = 0
for i in range(6):
  num = int(input("Digite o numero:"))
  if num % 2 == 0:
    soma += num
print(soma)

cont = 0
soma = 0
while cont != 6:
  num = int(input("Digite o numero:"))
  cont += 1
  if num % 2 == 0:
    soma += num
print(soma)
  

