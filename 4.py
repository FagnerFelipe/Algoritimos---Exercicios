""""
4. Um servidor registra a quantidade de pacotes recebidos em um intervalo de
tempo. Solicite ao usuário quantos pacotes foram recebidos e utilize um laço para
simular o processamento de cada pacote, exibindo a mensagem "Processando
pacote X" para cada um deles.
"""
# for i in range = laço de repetição

Quantidade = int(input("Digite a quantidade de pacotes recebido"))

for i in range(1,Quantidade + 1):
    print(f"Processando pacotes Recebido{i}")
