

def cabeca(texto : str):
  print("="*40)
  print("{:=^36}".format(texto).upper())
  print("="*40)

def fim():
  print("""  11. Novos numeros
  0. Terminar""")

opcao = ""
num1=num2=0


while opcao != 0:
  cabeca("Calculadora de dois numero")
  num1 = float(input("Digita o primeiro numero:"))  
  num2 = float(input("Digita o sengundo numero:"))
  
  while opcao != 11:
    print("="*40)
    print("""Seus numeros são {} e {}!
    Qual operação deseja?
    1. Soma
    2. Subtração
    3. Comparação""".format(num1, num2))
    fim()
    opcao = int(input())
    
    if opcao == 1:
      cabeca("Subtração")
      print("{} - {} = {}".format(num1, num2, num1-num2))
    elif opcao == 2:
      cabeca("Soma")
      print("{} + {} = {}".format(num1, num2, num1+num2))
    elif opcao == 3:
      cabeca("Comparação")
      if num1 > num2:
        print("{} é maior do que {}".format(num1, num2))
      elif num1 < num2:
        print("{} é maior do que {}".format(num2, num1))
      else:
        print(" Ambos são iguais")
    else:
      print("Operação ivalida" ,end=" ")
    