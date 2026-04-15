
""""7. Um sistema precisa calcular o volume total de dados trafegados em uma rede.
Solicite ao usuário quantos intervalos de tempo serão analisados. Para cada
intervalo, solicite a quantidade de dados em megabytes e, ao final, exiba o total
acumulado."""
Total_Volume = 0
Tempo = int(input("Digite o intervalo de tempo para analise "))
for i in range(1, Tempo +1):
    Volume = float(int(input(f"Qual a quantidade de dados em MB?({i})?")))
    Total_Volume = Total_Volume + Volume
    print(f"Valor total é {Total_Volume}")
