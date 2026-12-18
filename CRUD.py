# CRUD
dicionario = {}
try:
    while True:
        print("\n===MENU===")
        print("[1]-Cadastrar")
        print("[2]-Visualizar")
        print("[3]-Atualizar")
        print("[4]-Deletar")
        print("[5]-Visualizar dicionário")
        print("[0]-Sair")
        escolha = int(input("Escolha uma opção: "))
        if escolha == 0:
            print("Saindo...")
            break
        elif escolha == 1:
            nome = input("Cadastre um nome: ")
            if nome in dicionario:
                print("Usuário já cadastrado!")
            else:
                numero = int(input("Cadastre um número: "))
                dicionario[nome]=numero
                print(dicionario)
        elif escolha == 2:
            visualizar = input("Qual nome deseja visualizar: ")
            if visualizar in dicionario:
                print(dicionario[visualizar])
            else:
                print("Usuário não encontrado!")
        elif escolha == 3:
            atualizar = input("Qual nome deseja atualizar: ")
            if atualizar in dicionario:
                novo_numero = int(input("Digite um novo número: "))
                dicionario[atualizar] = novo_numero
                print(dicionario)
            else:
                print("Usuário não encontrado!")
        elif escolha == 4:
            deletar = input("Digite o nome para deletar: ")
            if deletar in dicionario:
                del dicionario[deletar]
                print(dicionario)
            else:
                print("Usuário não encontrado!")
        elif escolha == 5:
            print(dicionario)
        else:
            print("Opção inválida!")
except ValueError:
    print("Apenas números.")
