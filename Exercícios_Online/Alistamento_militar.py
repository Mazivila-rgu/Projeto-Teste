from datetime import date
nome = str(input("Qual é o seu nome?"))
ano = int(input("Qual é o seu ano de nascimento?"))
atual = date.today().year
idade =  atual - ano

if idade > 18:
  ano_atrasado = idade - 18
  print("""{}, voce tem {} de idade e ja deveria
  ter se alistado à {} anos, dirija-se a um local
  autorizado o mais urgente possivel para se alistar""".format(nome, idade, ano_atrasado ))
elif idade < 18:
  ano_em_falta = 18 - idade 
  print("""{} voce é menor de idade, so pode se alistar
  daqui a {} anos""".format(nome, ano_em_falta))
else:
  print("""{} voce ja maior de idade e deve se alistar,
  dirija-se a um local autorizado para se alistar""".format(nome))
  