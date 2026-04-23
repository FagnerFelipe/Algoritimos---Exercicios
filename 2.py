""""
2. Um administrador está configurando um servidor e precisa validar se uma porta
informada é válida. Solicite ao usuário um número de porta e verifique se ele está
no intervalo de 0 a 65535. Exiba se a porta é válida ou inválida."""


Porta = int(input("Digite o número de porta"))

if 0 <= Porta <= 65535:
    print("a porta é válida")
else: 
    print("a porta é inválida")