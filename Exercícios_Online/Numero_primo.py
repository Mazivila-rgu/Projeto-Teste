def cabeca(titulo: str):
  print("="*30)
  print("{: ^55}".format(titulo).upper())
  print("="*30)

cabeca("Par ou Impar")
print("""Prentende usar que estrutura?
1. While
2. for
Opção: """, end=" ")
opcao = int(input())

num = int(input("Digite o numero:"))
cont = 0

if opcao == 1:
  cabeca("While") # nao retorna nenhum valor no acode
  
  i = 0
  while i != num :
    i+=1
    result = num%i
    if result == 0:  
      cont += 1
      print( "[{}✓]".format(i), end=" ")
    
    else:
      
      print( "{}".format(i), end="  ")
       
    
  if cont > 2:
    print("\n O numero {} não é Primo, \nporque é divisivel {} vezes".format(num, cont))
  elif cont == 2:
    print(" O numero {} é Primo, \nporque é divisivel {} vezes".format(num, cont))
   
elif opcao == 2:
  cabeca("For") # nao retorna nenhum valor no acode

  
  for i in range(1, num+1):
    result = num%i
    if result == 0:  
      cont += 1
      print( "[{}✓]".format(i), end=" ")
    
    else:
      
      print( "{}".format(i), end="  ")
    
    
   
      
    
  if cont > 2:
    print("\n O numero {} não é Primo, \nporque é divisivel {} vezes".format(num, cont))
  elif cont == 2:
    print(" O numero {} é Primo, \nporque é divisivel {} vezes".format(num, cont))
