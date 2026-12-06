while True:
  num = int(input("Que tabuada deseja ver? 0. Termina"))
  print(f"Tabuada de {num}")
  if num <= 0:
    break
  for i in range(0,10):
    i += 1
    print("{} x {} = {}".format(num, i, num*i))
    