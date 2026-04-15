"""6. Um cliente tenta se conectar a um servidor, podendo realizar no máximo três
tentativas. Utilize um laço de repetição onde, a cada tentativa, o usuário informe se
a conexão foi bem-sucedida. Caso seja informada uma resposta positiva, encerre
o processo informando sucesso. Caso contrário, continue até atingir o limite de
tentativas.
"""
Tentativas = 3
Valido = 123456
for i in range(1,Tentativas + 1):
 Senha_Digitada = int(input("Digite a Senha:"))
 if Senha_Digitada == Valido:
    print("Login efetuado com sucesso")
    break
 else:
   print(f"Tentativa de login falhou({i}/{Tentativas})")
