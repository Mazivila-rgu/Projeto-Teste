
velocidade_carro = float(input("Qual é a velovidade atuatual?"))
# velocidade_limit = 80
# Multa de 50 MZN por km/h

if velocidade_carro >= 80:
  velocidade_excedida = velocidade_carro - 80
  multa = velocidade_excedida * 7
  print("Excedeu a velocidade em {} km/h e a multa é de {} MZN".format(velocidade_excedida, multa))
else:
  print("Tenha um bom dia!")