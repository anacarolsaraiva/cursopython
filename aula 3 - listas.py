#Toda lista no python vem dentro de colchetes

lista_vendas = [100, 50, 1000, 800, 35]


#O correto é uma lista ter um tipo de carácter, por exemplo, não existe ma possibilidade uma lista ter carácteres numéricos e carácteres de texto, se existir
 #o ideal é aplicar o tratamento para toda a lista obter somente um tipo de carácter

 #Eu quero pegar o tamanho da minha lista de vendas:
print(len(lista_vendas)) #Resultado: 5    ou seja, tenho 5 carácteres na minha lista de vendas

#eu quero pegar o índice "1" da lista:

print(lista_vendas[1]) #Resultado: 50

#Pegar o último item da lista:

print(lista_vendas[-1]) #Resultado: 35

#Eu quero somar todos os itens:
print(sum(lista_vendas)) #Resultado: 1985

#Eu posso também salvar em uma variável:
total_vendas = sum(lista_vendas)
print(total_vendas) #Resultado: 1985

#max, min, medio
print(min(lista_vendas)) #Resultado: 35
print(max(lista_vendas)) #Resultado: 1000
print(total_vendas / len(lista_vendas)) #Resultado: 397.0
#OU posso aplicar o tratamento da quantidade de vendas, com a variável "qtd_vendas":

#Tamanho lista:
qtd_vendas = len(lista_vendas)
print(qtd_vendas) #Resultado: 5

print(min(lista_vendas)) #Resultado: 35
print(max(lista_vendas)) #Resultado: 1000
print(total_vendas / qtd_vendas ) #Resultado: 397.0

#encontrar um elemento na lista 
#Eu quero pegar a posicao da vendo 1000, eu vou pegar a "posicao do elemento"... Primeiro eu verifico se a venda existe na lista:
print(1000 in lista_vendas) #Tem "1000 na lista_vendas?"
#Resultado: True

lista_produtos = ["iphone", "ipad","apple watch", "airpod", "macbook"]
print("airpod" in lista_produtos) #Resultado: true

#Se eu colocar um produto que não existe na lista, vai dizer "false" que não existe. Exemplo:

print("Mac Mini" in lista_produtos) #Resultado: False pois não existe na lista

print("Airpod" in lista_produtos) #Resultado: False  -> pois está com o "a" maiúsculo

#Para encontrar a posicao do produto:

posicao = lista_produtos.index("airpod")
print(posicao) #Resultado: 3  -> o airpod está na posicao "3" na lista. Diferente de encontrar a posicao de numeros, textos 

#Pegar um pedaco da minha lista:
pedaco_lista = lista_produtos[posicao:]
print(pedaco_lista) #Resultado: 'airpod', 'macbook'

#########################################################################################
produto = "airpod"
print(produto.capitalize())

produto = produto.capitalize()
print(produto)

produto = produto.lower()
print(produto)

produto = produto.strip()
print(produto)
##########################################################################################
#Exercitar o conteudo visto até o minuto 17:52 e dar continuidade depois.