""""
1. Um sistema de monitoramento verifica se um dispositivo está ativo com base em
um código retornado. Solicite ao usuário um código inteiro. Se o código for 200,
exiba "Dispositivo ativo". Caso contrário, exiba "Dispositivo inativo"."""

# input = solicita que algo seja digitado
# int = transforma um valor inteiro
Codigo = int(input("Digite o código de monitoramento"))

if Codigo == 200:
    print("Dispositivo ativo")
else: 
    print("Dispositivo inativo")
