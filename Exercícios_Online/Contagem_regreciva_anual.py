import time

for i in range(10, -1, -1):
  print(i)
  time.sleep(1)
  if i == 0:
    print("Feliz ano novo!")