print("{:=^40}".format(" Atendimento ao cliente "))
valor = float(input("Qual é o valor a pagar?"))
print("""Escolha um metodo de pagamento:
1. A vista (Dinheiro/Cheque)
2. A vista cartão
3. Cartão em duas parcelas
4. Cartão em tres ou mais parcelas""")

pagamento = int(input("Qual é a opção: "))

if pagamento == 1:
  total = valor - (valor*0.10)
  print("O valor da sua mecadoria com o desconto é de {:.2f} MZN".format(total))
elif pagamento == 2:
  total = valor - (valor*0.05)
  print("O valor da sua mecadoria com o desconto é de {:.2f} MZN".format(total))
elif pagamento == 3:
  total = valor
  valor_parcela = total / 2
  print("O valor da sua mecadoria é de {:.2f} MZN e sera {:.2f} MZN por parcela".format(total, valor_parcela))
elif pagamento == 4:
  total = valor + (valor*0.25)
  parcela = int(input("Em quantas vezes deseja parcelar?"))
  valor_parcela = total / parcela
  if parcela >= 3:    
    print("O valor da sua mecadoria com os juros é de {:.2f} MZN e cada parcela sera {:.2f} MZN".format(total, valor_parcela))
  else:
    print("Opçao invalida")
    
else:
  print("Opçao invalida")