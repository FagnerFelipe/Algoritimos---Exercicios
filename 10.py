"""10. Um link de rede possui capacidade máxima de 100 Mbps. Solicite ao usuário o
valor atual de utilização do link. Caso o valor ultrapasse o limite, exiba uma

mensagem indicando sobrecarga. Caso contrário, informe que a operação está
normal."""

Capacidade = int(input("Qual a capacidade do link utilizado em Mbps"))
if Capacidade <= 100:
     print("Operação ocorrendo de forma normal")
else: 
     print("Valor utrapassa o limite,(Sobrecarga)")

