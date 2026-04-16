"""9. Um sistema realiza medições de latência de rede. Solicite ao usuário quantas
medições serão feitas. Para cada medição, solicite o valor da latência e, ao final,
calcule e exiba a média dos valores informados."""

Total_latência = 0
medição = int(input("Digite quantas medições serão feitas"))
for i in range (1, medição +1):
    Valor = float(int(input(f"Qual o valor da latência?({i})")))
    Total_latência = Total_latência + Valor
print(f"a quantidade media da latência é {Total_latência / i}")

