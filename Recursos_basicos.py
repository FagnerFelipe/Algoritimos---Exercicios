# Declarar variáveis
nome = " recebe variavel"
contador = 0
print("valor da variável do contador",contador)


print("#######################################")
print("Declaração de variáveis")

#======================================================
# listas
lista =[]# criar uma lista vazia, ou seja sem elementos
print(len(lista))
lista.append(2) # append, insere um elemento no final da lista
lista.append(3)
lista.append("texto")
print(len(lista))
print(lista)

print("pop",lista.pop()) # retira o ultimo item da lista

print(lista[0]) # [0] = acessa o primeiro elemento da lista (Posição 0)


print("#######################################")
print("Listas")
#=======================================================

#Estrutura de descisão


# if teste_variavel_que_retorna_verdadeiro_ou_falso:
# -> comandos que seram executados se teste for verdadeiro
# else:
# comandos que seram executados se o teste for falso
if True:
    print("Entrou no bloco de verdadeiros")
else:
    print("entrou no bloco de falsos")

valor = 10
if valor:
    print("Entrou no bloco dos verdadeiros com valor diferente de zero")
else:
    print("Bloco falso com valor igual de zero")

if valor > 5 and valor < 20:
    print("valor entre 6 e 19")

lista = [1,2,3,4,5,6,7,8,9,20,30,40,50,51,53]
pares = [num for num in lista if num % 2 == 0] # teste e funcionou
print("valores par", pares)

for elemento in lista:
    if elemento % 2 == 0:
        print("valor par:", elemento)

dinheiro = int(input("Digite um valor para converter em notas:"))
moedas = [100,50,20,10,5,2]
for moeda in moedas:
    quantidade = int(dinheiro / moeda)
    dinheiro = dinheiro % moeda
    if quantidade != 0:
     print(f"Quantidade de moedas de {moeda} é {quantidade}")    
print("#######################################")
print("Estrutura de descisão")