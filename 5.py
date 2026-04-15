"""""
5. Um administrador deseja verificar se um endereço IP pertence à rede local.
Solicite ao usuário um IP no formato texto e verifique se ele começa com "192.168".
Exiba se o IP é local ou externo.
"""
IP = input("Digite o IP")
if "192.168." in IP [:8]:
 print("O ip e local")
else:
 print("IP Externo") 
