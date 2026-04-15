""""
3. Um roteador classifica pacotes com base no tamanho. Solicite o tamanho do
pacote em bytes. Se for menor que 500, classifique como "Pequeno". Se estiver
entre 500 e 1500, classifique como "Médio". Caso seja maior, classifique como
"Grande"."""

Pacote =int(input("Digite o tamanho do pacote em bytes"))
if Pacote <= 500:
    print("Pequeno")
elif 500 < Pacote <= 1500:
    print("Médio")
else:
    print("Grande")