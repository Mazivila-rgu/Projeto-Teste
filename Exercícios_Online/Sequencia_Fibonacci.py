
n = 10
ultimo = ""
nfib = 0
n1 = 0
n2 = 1
print("{} => {}".format(n1, n2), end="")
while n != 0:
  for i in range(0, n-2):
    priximo = n1 + n2
    if priximo >= n2:
      n1 = n2
      n2 = priximo
    print(" => {}".format(priximo), end="")
  print(" Continua... ")
  n = int(input("Quantos termos a mais deseja ver?"))

    