
# 5 MZN por km, dentro de 200km
# 4.5 MZN por km, se for mais de 200km

distancia = int(input("Qual é a distanvia percorida?"))

if distancia <= 200:
  valor = distancia * 5
elif distancia >= 200:
  valor = distancia * 4.5

print("Para os {} Km percoridos, o valor a pagar é de {:.2f} MZN".format(distancia, valor))
  
  
  