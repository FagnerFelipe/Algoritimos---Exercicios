def exibirMenu():
    menu = """
#=====================================#
#    PROGRAMA DE CLIENTES DO IFRN     #
#=====================================#
Escolha uma opção abaixo:
1 - Cadastrar cliente 
2 - Remover cliente
3 - Listar clientes
4 - Encerrar programa 
           """
    print(menu)

def cadastrarCliente():
    cliente = input("Digite o nome do cliente:")
    clientes.append(clientes)

def removerCliente():
    nome = input("Digite o nome do cliente: ")
    indice = 0
    for cliente in clientes:
        if nome in cliente:
            conf = input(f"O usuário remover é {cliente}? S ou N?")
            if conf.lower() == "s":
                del clientes[indice]
                print("Cliente removido com sucesso!!!")
                input("Digite qualquer tecla para continuar....")
                return
        indice = indice + 1
    print("Cliente não encontrado!!!")
    input("Digite qualquer tecla para continuar....")

clientes = []

while True:
    exibirMenu()
    opcao = int(input("Digite uma opção:"))
    match opcao:
        case 1:
            cadastrarCliente()
        case 2:
            removerCliente()
        case 3:
            listarClientes()
        case 4:
            print("Programa encerrado com sucesso!")
            break