"""11. Um firewall permite conexões apenas em determinadas portas. Solicite ao
usuário a entrada de várias portas, uma por vez, até que ele decida parar. Ao final,
exiba apenas as portas que são permitidas, considerando como válidas as portas
80 e 443."""


conexão = int(input("Digite a porta de entrada"))
porta = [80, 443]
for i in range(conexão):
 if conexão == porta:
    print(f"As portas validas são {porta} ")

   
