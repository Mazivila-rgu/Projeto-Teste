"""Falta: prestacao minima sobre o emprestimo
          limite do emprestimo por salario
          definir se o imprestimo sera por parcelas ou por financiamento( agiotagrm )"""

salario = float(input("Qual é o seu salario?"))
emprestimo = float(input("Qual é a quantia do emprestimo?"))
parcela = int(input("Em quantas parcelas deseja pagar?(Mês)"))

prestacao = (emprestimo + emprestimo *0.40) / parcela
if salario*0.3 >= prestacao:
  print("Empretimo cosedido")
else:
  print("Nao é possivel fazer o emprestimo")

print("{:.2f}".format(prestacao))