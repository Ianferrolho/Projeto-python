x = float(input("Insira o 1º número: "))
y = float(input("Insira o 2º número: "))
pergunta = input("Que operação desejas fazer? (1-soma); (2-subtração); (3-multiplicação); (4-divisão); (5-raíz); (6-expoente) ")
if (pergunta == 1 or pergunta == "soma"):
  sum = x + y
  print(sum)
if (pergunta == 2 or pergunta == "subtração"):
  sub = x - y
  print(sub)
if (pergunta == 3 or pergunta == "multiplicação"):
  mult = x * y
  print(mult)
if (pergunta == 4 or pergunta == "divisão"):
  div = x / y
  print(div)
if (pergunta == 5 or pergunta == "raíz"):
  sqrt = x**(1/y)
  print(sqrt)
if (pergunta == 6 or pergunta == "expoente"):
  exp = x**y
  print(exp)

  

