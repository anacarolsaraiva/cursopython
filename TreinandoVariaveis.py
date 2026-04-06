# String - Texto
# Int - Número Inteiro
# Float - Número decimal
# Boolean - Operador Lógico (Verdadeiro ou Falso)

# Numero inteiro

Faturamento = 30.00
Custo = 10.00
Imposto = 5.00
print("Custo", Custo)
print("Imposto", Imposto)

Resultado = Custo + Imposto


print("Faturamento", Faturamento)
print("Resultado", Resultado)

Ganho = 10.00
Bonificacao = 15.00
Faturamento = Ganho + Bonificacao

print("Faturamento", Faturamento)  # 25.0

# Operadores Lógicos

# Soma = +
# Subtracao = -
# Multiplicacao = *
# Divisao = /
# Para obter a parte inteira da divisao = // (Floor Division)
# Para obter o resto da divisao = % (Percentual)

print(100 / 5)  # 20.0 (O valor float, com casa decimal)

print(100 // 5)  # 20 (O valor "inteiro")

print(100 % 5)  # 0 (O "resto" da divisao)

print(225 / 10)  # 22.5

print(225 // 10)  # 22

print(225 % 10)  # 5 -> Resto da divisao entre 225 e 10

print("Resultado", 225 / 10 * 35 + 2000)


# Treinando texto

Resultado = 225 / 10 * 35 + 2000

print("O faturamento foi de", Resultado)
# --------------------------------------------------------------------------------------------------
# CRIAR VARIÁVEIS PARA ARMAZENAR:
# Meu Nome
# Minha Idade
# Minha Cidade

meu_nome = "Ana Carolina"
minha_idade = 29
minha_cidade = "Brasília"
texto = f"Meu nome é {meu_nome}, tenho {minha_idade} anos, moro em {minha_cidade}."

# Resultado: Meu nome é Ana Carolina, tenho 29 anos, moro em Brasília.
print(texto)

minha_cidade_natal = "Goiânia, Goias"
texto = f"Meu nome é {meu_nome}, minha idade é {minha_idade}, moro em {minha_cidade}, sou natural de {minha_cidade_natal}"
# Resultado: Meu nome é Ana Carolina, tenho 29 anos, moro em Brasília, sou natural de Goiânia, Goias.
print(texto)

# CRIAR DUAS VARIÁVEIS COM NÚMEROS E:
# Somar os valores
# Mostrar o Resultado


Valor_Salario = 5000.00
Valor_Benefícios = 1500.00
Resultado = 5000.00 + 1500.00
Profissao = "Analista de TI"
print(Resultado)  # Resultado: 6500.0
print(Valor_Salario)  # Resultado: 5000.0

texto = f"Meu nome é {meu_nome}, tenho {minha_idade} anos, moro {minha_cidade}, sou natural de {minha_cidade_natal}. A minha profissão é {Profissao}, ganho salário de {Valor_Salario:,.2f} com benefícios totalizando em {Valor_Benefícios:,.2f}, somando no total de {Resultado:,.2f}"
print(texto)  # Resultado: Meu nome é Ana Carolina, tenho 29 anos, moro em Brasília, sou natural de Goiânia, Goiás. A minha profissão é Analista de TI, ganho salário de 5.000,00 com benefícios totalizando em 1.500,00, somando o total de 6.500,00

# Criar uma variável preco = 50 e outra quantidade = 3 e calcular o valor total da compra
Preco = 50.00
Quantidade = 3.00
Resultado = Preco + Quantidade

print(f"R$ {Resultado:,.2f}")  # Resultado: R$ 53.00

# Criar uma variavel com o meu salario e:
# Aumentar em 10%
# Mostrar o Valor

Valor_salario = 5000.00

# Atualizar para o Novo valor específico:

Valor_salario = 10212.00
texto = f"O valor salário é {Valor_salario:,.3f}"
print(texto)
Resultado = Valor_salario + Valor_salario * 10 / 100

print(f"Novo Salário: R$ {Resultado:,.3f}")

# OPERADORES MATEMÁTICOS

a = 20
b = 3

Resultado_Soma = a + b
print(Resultado_Soma)

Resultado_subtracao = a - b
print(Resultado_subtracao)

Resultado_Divisao = a / b
print(Resultado_Divisao)

Resultado_Divisao_Inteira = a // b
print(Resultado_Divisao_Inteira)

Resultado_Resto = a % b
print(Resultado_Resto)

if Resultado_Resto % 2 == 1:
    print("O número é par")
else:
    print("O número é ímpar")

# Crie um programa que receba um número e mostre:
# O dobro
# O triplo
# A raiz quadrada(dica: ** 0.5)

Numero = 10
Dobro = Numero * 2
Triplo = Numero * 3
Raiz_quadrada = Numero ** 0.5

print(Numero)  # Resultado: 10
# Resultado: O número digitado foi: 10
print(f"O número digitado foi: {Numero}")
print(f"O dobro é: {Dobro}")  # Resultado: O dobro é: 20
print(f"O triplo é: {Triplo}")  # Resultado: O triplo é: 30
# Resultado: A raíz quadrada é 3.16
print(f"A raíz quadrada é {Raiz_quadrada:.2f}")

# OPERADORES RELACIONAIS

# 1 - Crie duas variáveis

x = 10
y = 10

# 1- x é maior que y?------------------

if x > y:
    print("x é maior que y")
else:
    print("Não, x não é maior que Y")

    # 2- x é igual a y?--------------

if x == y:
    print("x é igual a y")
else:
    print("Não, x não é igual a y")

# 3- x é diferente de y?---------

if x != y:
    print("X é diferente de Y")
else:
    print("Não, x não  é igual a y")
############################################################################################
# Emitir o resultado com valor lógico:

# 1- x é maior que y?----------------
print(f"x é maior que y? {x > y}")

# 2- x é igual a y?---------------
print(f"x é igual a y? {x == y}")

# 3- x é diferente de y?----------
print(f"x é diferente de y? {x != y}")
#######################################################################################
# Criar um programa que verifica se a pessoa é maior de idade (idade > 18)

idade = 13
print(f"A pessoa é maior que 18 anos {idade > 18}")

if idade > 18:
    print("A pessoa é maior de idade")
else:
    print("Não, a pessoa não é maior de idade")

########################### Exercicio aplicado no curso#################################

nome = "ana carolina saraiva"
email = "anacarolinasaraiva66@gmail.com"

# Descubra o servidor do email
servidor = email[20:]
print(servidor)  # Resultado: @gmail.com

posicao = email.find("@")
print(posicao)  # Resultado: 20

servidor = email[:posicao]
print(servidor)  # Resultado: anacarolinasaraiva66

# Resposta do professor

# Descubra o servidor do email
# Descubro a posicao:
posicao = email.find("@")
servidor = email[posicao:]
print(servidor)  # Resposta: @gmail.com

# Se eu quiser retirar o "@", coloco + 1, a frente da posicao:
posicao = email.find("@")
servidor = email[posicao+1:]
print(servidor)  # Resposta: gmail.com
######################

# Descubra o 1º nome do usuario
primeiro_nome = email[:3]
print(primeiro_nome)  # Resultado: ana

# Resposta do professor
posicao_espaco = nome.find("c")
primeiro_nome = nome[:posicao_espaco]
print(primeiro_nome)  # Resposta "ana"

# Quero colocar a primeira letra maiuscula
primeiro_nome = primeiro_nome.capitalize()
print(primeiro_nome)  # Resposta "Ana"


# Criar uma mensagem personalizada dizendo "Usuario 1° nome foi cadastrado com sucesso no email tal"

texto = "Usuário 1º nome, foi cadastrado com sucesso no e-mail 'anacarolinasaraiva66@gmail.com'"
print(texto)

# Resposta do professor
mensagem = f"Usuario {primeiro_nome}, foi cadastrada com sucesso no e-mail {email}"
print(mensagem)
# Resultado: Usuário Ana, foi cadastrada com sucesso no e-mail anacarolinasaraiva66@gmail.com
###################################################################################
# exercicios slicing

# 1 - Dada a String:

texto = "python"

# Pegue apenas as 3 primeiras letras

# Para saber o tamanho do texto:
print(len(texto))  # R: 6

posicao = texto.find("h")
primeiras_letras = texto[:posicao]
print(primeiras_letras)  # Resultado: pyt

# OU:

print(texto[:3])  # R: pyt

# Pegue apenas as 3 últimas letras
ultimas_letras = texto[posicao:]
print(ultimas_letras)  # Resultado: hon

# OU:

print(texto[-3:])  # R: hon

# Pegue a string inteira, mas pulando de 2 em 2 caracteres
print(texto[::2])  # Resultado: pto

# 2- Dada a lista:
numeros = [10, 20, 30, 40, 50, 60]
print(len(numeros))

# Pegue os 3 primeiros elementos
print(numeros[:3])  # R: [10, 20, 30]

# Pegue os dois últimos elementos:
print(numeros[-2:])  # [50, 60]
# OU:
print(len(numeros))  # R: 6
print(numeros[4:])  # [50, 60]

# Pegue o índice 2 até o 4
print(numeros[2:5])  # R: [30, 40, 50]

## 3 - Inverta a string:

palavra = "programacao"
invertida = palavra[::-1]
print(invertida)  # R: oacamargorp

# Inverter a palavra, mas pegando apenas uma letra sim e uma letra não (pulando de 2 em 2)

palavra = "programacao"
invertida = palavra[::-2]
print(invertida)  # R: ocmrop

## 4 - Dada a lista:

valores = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Pegue apenas os números pares usando slicing
print(valores[1::2]) #R: [2, 4, 6, 8, 10]
      # O :: vai até ao final da lista, iniciando pelo índice 2 (posicao 1)

# Pegue os elementos de trás para frente pulando de 2 em 2
print(valores[::-2]) #R: [10, 8, 6, 4, 2]

## 
##