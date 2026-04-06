faturamento = 1000
custo = 600

lucro = faturamento - custo

print("O lucro foi de", lucro)

# Para obter o resultado, eu faço o "print"
# os textos eu coloco entre "aspas" e número (int) sem aspas

# concatenação

print("O lucro foi de", lucro, "e o faturamento foi de", faturamento)

# eu posso simplesmente printar, citando as variáveis com o sinal de "+"

texto = "O lucro foi de" + \
    str(lucro) + "e o faturamento foi de" + str(faturamento)
# str significa "string"
print(texto)  # o resultado saiu "O lucro foi de400e o faturamento foi de1000"

# para separar a frase:

# 1ª forma - Colocar o espaço entre a "aspas" e "texto"
texto = "O lucro foi de " + \
    str(lucro) + " e o faturamento foi de " + str(faturamento)
print(texto)

# 2ª forma - É mais fácil e intuitivo.
#  Colocar "f" (formate) para formatar texto e aspas
# para declarar as variáveis. Por exemplo:

texto = f"O lucro foi de R${lucro} e o faturamento foi de R${faturamento}"
print(texto)  # Resultado: O lucro foi de R$400 e o faturamento foi de R$1000

# quebrar textos:

# O usuário informou o e-mail dessa forma com letra maiúscula e espaço antes e depois
email = " EMAIL_FALSO@gmail.com "

# Não é interessante armazenar o e-mail com a forma que o usuário escreveu
# é importante formatar, pois o usuário pode ter colocado espaço, letra maiúscula...
# para tornar o e-mail com letra minúscula, aplicar o "lower"

# o resultado " e_mail_falso.com ", para retirar que as letras fiquem minúsculas
print(email.lower())
# aplica o "strip" para retirar os espaços duplicados, antes do texto, final do texto...
print(email.strip())
# o resultado foi "EMAIL_FALSO@gmail.com" -> Saiu com as letras maiúsculas, conforme formatação do usuário#

# para que o e-mail fique sem letra maiúscula e sem espaço:

email = email.lower()  # colocar em letra minúscula
email = email.strip()  # ajustar os espaços vazios
print(email)  # Resultado - "email_falso@gmail.com"


# Os textos em python possui carácteres, cada letra é um carácter, então para saber qual é o tamanho
# de carácteres do e-mail, aplica-se a função "len" que é de length que significa "Tamanho". Ex:

print(len(email))  # resultado - 21

# posicao -> Saber em qual posicao de carácter que a letra se encontra
posicao = email.find("e")
print(posicao)  # resultado - 0, pois a frase inicia na posicao "0"

#Pedacos do texto -> Eu sempre pego o indice Ex:
print(email[1]) #O resultado é "m" por estar na posicao 1

#O indice sempre é declarado dentro de colchetes "[]"

print(email[0]) #O resultado é "e" por estar na posicao 0

#Eu posso pedir para pegar os carácteres da posicao 11 até 13, com a seguinte logica:

print(email[11:13]) #Resultado: @g pois a posicao 11 é do @ e a posicao 12 é do "g", 
                    # a resposta final é exclusivo, nesse exemplo aqui não pega o 13. A resposta inicial
                    # é "Inclusivo"
                    #Esse processo se chama "Slice"

#Eu posso pegar a partir de uma posicao da frase até o final, por exemplo:
print(email[11:]) #Resultado: @gmail.com

#Posso também aplicar da seguinte forma:
servidor = email[11:]
print(servidor) #Resultado: @gmail.com 

#Se houver uma alteracao no e-mail, deve tornar dinâmico a passagem dos carácteres, não deixando "Fixo" 
  # o valor anterior, exemplo:

#declaro a posicao:
posicao = email.find("@") #Para findar no @
print(posicao) #Resultado: email_falso

#pecados do texto:
Servidor = email[posicao:]
print(Servidor) #Resultado: @gmail.com

Servidor = email[:posicao]
print(Servidor) #Resultado: email_falso


Servidor = email[posicao+1:] #A logica vai pegar a partir da posicao + 1, ou seja, a partir do g, não incluindo o "@"
print(Servidor) #Resultado: gmail.com

#trocar um pecado do texto:
#Eu quero trocar o servidor de @gmail.com para @yahoo.com:
novo_email = email.replace("gmail.com", "yahoo.com.br") #para troca de texto utilizo a funcao "replace"
print(novo_email) #Resultado: falso@yahoo.com.br

#Para converter letra minúscula para letra maiúscula:

#A funcao capitalize converte somente a primeira letra da primeira palavra 
#maiuscula

nome = "joao lira"
nome = nome.capitalize() 
print(nome) #Resultado: Joao lira (somente a primeira letra que saiu maiuscula "J")

#A funcao title converte de minuiscula para maiuscula  a primeira letra de todas as palavras da frase:
nome = "joao lira"
nome = nome.title()
print(nome) #Resultado: Joao Lira (Converteu para maiuscula as primeiras letras de cada palavra)

# Funcao "Upper" - coloca todas as letras maiusculas... O contrario da funcao lower que coloca 
                 #todas as letras maiusculas
nome = "joao lira"
nome = nome.upper()
print(nome) #Resultado: JOAO LIRA

#Formatacao numerica

#Para visualizar um milhão de reais (1.000.000,00) eu não posso utilizar ponto, pois no python serve 
 #para separar casas decimais. Para uma organizacao visual eu coloca o underline "_", exemplo:

Faturamento = 1_000_000
Custo = 600
Lucro = Faturamento - Custo
texto = f"O Lucro foi de R${Lucro} e o faturamento foi de R${Faturamento}"
print(texto) #Resultado: O Lucro foi de R$999400 e o faturamento foi de R$1000000
print(Faturamento) #Resultado: 1000000 -> O "_" nao edita o numero, apenas uma formatacao

#Para formatar variáveis numéricos:

texto = f"O Lucro foi de R${Lucro:,} e o faturamento foi de R${Faturamento:,}"
#Eu coloco a vírgula "," após a variável numérico, para indicar ao python que quero um separador de milhar

print(texto) #Resultado: O Lucro foi de R$999,400 e o faturamento foi de R$1,000,000

#a vírgula demonstra ao python que eu quero que aquele número esteja em formato "milhar".

#Para evidenciar que aquele número possui casa decimal, eu coloco ponto ".", a quantidade de casas decimais
 #conforme exemplo, são duas casas decimais e f de "Float" - ,.2f:

texto = f"O Lucro foi de R${Lucro:,.2f} e o faturamento foi de R${Faturamento:,.2f}"
print(texto) #Resultado: O Lucro foi de R$999,400.00 e o faturamento foi de R$1,000,000.00

#Se eu quero "uma" casa decimal, faço da seguinte maneira:
texto = f"O Lucro foi de R$ R${Lucro:,.1f} e o faturamento foi de R${Faturamento:,.1f}"
print(texto) #Resultado: O Lucro foi de 999,400.0 e o faturamento foi de R$1,000,000.0

Lucro = faturamento - custo
margem = lucro / faturamento
texto = f"O Lucro foi de R${Lucro:,.2f} e o faturamento foi de R${Faturamento:,.2f} e a margem foi de {margem:,.2%}"
print(texto) #Resultado: O Lucro foi de R$400.00 e o faturamento foi de R$1,000,000.00 e a margem foi de 40.00%

#A margem eu coloquei na formatação de número com casa decimal em percentual -> {margem:,.2%}
#Se eu quiser apenas com uma casa decimal, coloco com a seguinte formatação:

texto = f"O Lucro foi de R${Lucro:,.2f} e o faturamento foi de R${Faturamento:,.2f} e a margem foi de {margem:,.1%}"
print(texto) #Resultado: O Lucro foi de R$400.00 e o faturamento foi de R$1,000,000.00 e a margem foi de 40.0%




