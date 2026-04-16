"""8. Durante uma transmissão de dados, alguns pacotes podem ser perdidos. Solicite
ao usuário o número total de pacotes enviados e a quantidade de pacotes
recebidos. Calcule e exiba a quantidade de pacotes perdidos."""


Total = int(input("Digite o total enviado"))
Quantidade = int(input("Digite a quantidade recebida"))
print(f"Quantidade de pacotes perdidos foi de  {Total - Quantidade}")