faturamento = input("Preencha com o faturamento (apenas números)") #A informação de input sempre vem como "texto", nunca como "numero"
#print(faturamento)
faturamento = faturamento.replace("R$", "").replace(",", ".") #Se vier "R$" ou "Virgula", posso trocar o "R$" por um texto vazio (removendo o "R$"), eu devo aplicar o replace (realizar troca)
#eu estou trocando o R$ por carácter vazio e vírgunta "," por ponto ".". Resultado:

#Posso passar como casa decimal, aplicando o float
faturamento = float(faturamento) #eu informei no terminal "R$1500.20"
custo = 600
lucro = faturamento - custo
print(lucro) #Resultado: 900.2

#Ex:
#faturamento = "15000" #não tem como fazer dessa forma, em "texto". O correto é fazer da seguinte forma:
#faturamento = int(faturamento)
#Custo = 600
#lucro = faturamento - custo
#print(lucro)
#Nunca vai funcionar, pois o input só aceita "texto". Para funcionar com números deve fazer da seguinte forma:
#faturamento = int(faturamento)
#custo = 600
#lucro = faturamento - custo
#print(lucro) #Resultado: 14400

#PONTOS DE ATENÇÃO. POR EXEMPLO:

#vendas_dia1 = input("Vendas Dia 1:") # 1000
#vendas_dia2 = input("Vendas Dia 2:") #500

#Se eu faço dessa forma, eu concateno o texto:

#print(vendas_dia1 + vendas_dia2) #1000500

#O correto é transformar em "float"

vendas_dia1 = float(input("Vendas Dia 1:"))
vendas_dia2 = float(input("Vendas Dia 2:"))
print(vendas_dia1 + vendas_dia2) #1500.0

#Exemplo com número inteiro:

vendas_dia1 = int(input("Vendas Dia 1:"))
vendas_dia2 = int(input("Vendas Dia 2:"))
print(vendas_dia1 + vendas_dia2) #1500

