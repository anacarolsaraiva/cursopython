faturamento = 1100 # numero inteiro             
custo = 600 # numero inteiro



print("Faturamento", faturamento)
novas_vendas = 1000
faturamento = faturamento + novas_vendas

imposto = 0.15 * faturamento # imposto de 15%
print(imposto)


lucro = faturamento - custo - imposto
print("Faturamento", faturamento)
print("Custo", custo)
print("Lucro", lucro)


mensagem = "O faturamento da loja foi 2100" # String
teve_lucro = True # boolean

margem_lucro = lucro / faturamento
print("Margem", margem_lucro)



#int - numeros inteiros
#float = numeros casa decimal -> o que separa o numero das casas decimais é o "." e não ",", pois as linguagens de programação seguem o padrão americano
#strings = texto
#boolean = booleanos (True False)

#operadores especiais:

#mod -> % (percentual)
# resto da divisão de um número pelo outro
#10 % 3
print(10 %  3)

#Para saber quantos anos equivale a 310 meses
anos = 310 / 12 
print(anos) #resulta em 25.83333333333333
#Para transformar em número inteiro (int), tenho duas formas:
#1º coloco a divisão 310/12 dentro de um "int", que pega a parte "inteira" da divisão
anos = int(310 / 12)
print(anos, "anos") #O resultado sai "25 anos"

#2º forma é colocar 310/12 dentro de um rond (arredondamento), porém o round é um operador matemático, então vai arredondar para cima 
anos = round(310 / 12)
print(anos, "anos") #resulta me 26 anos


#floor division -> // (a parte inteira da divisão) 
print(310 // 12) #resulta em "25 anos", ou seja, me da a parte inteira da divisão, o floor division, simplifica a logica da divisão comum "/"

#para obter o resto da divisão com o operador "mod":
print (310 //12)

#OU
anos = int(310/12)
print(anos, "anos")

meses = 310 % 12 #resto da divisao
print(meses, "meses") #resulta em 10 meses