dinheiro = int(input("Digite um valor para converter em notas:"))
moedas = [100,50,20,10,5,2]
for moeda in moedas:
    quantidade = int(dinheiro / moeda)
    dinheiro = dinheiro % moeda
    if quantidade != 0:
     print(f"Quantidade de moedas de {moeda} é {quantidade}")  