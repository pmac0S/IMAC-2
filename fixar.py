# CRUD para fixar
dicionario = {}
while True:
    try:
        print("\n===MENU===")
        print("[1] - Cadastrar")
        print("[2] - Visualizar")
        print("[3] - Atualizar")
        print("[4] - Deletar")
        print("[5] - Visualizar dicionário")
        print("[0] - Sair")
        opcao = int(input("Escolha uma opção: "))
        if opcao == 0:
            print("Saindo...")
            break
        elif opcao == 1:
            cadastrar = input("Digite um nome para cadastrar: ")
            if cadastrar in dicionario:
                print("Usuário já cadastrado!")
            else:
                numero = int(input("Digite um número: "))
                dicionario[cadastrar] = numero
                print("Cadastro realizado com sucesso!")
        elif opcao == 2:
            visualizar = input("Digite um nome para visualizar: ")
            if visualizar in dicionario:
                print(dicionario[visualizar])
            else:
                print("Usuário não encontrado!")
        elif opcao == 3:
            atualizar = input("Digite um nome para atualizar: ")
            if atualizar in dicionario:
                novo_numero = int(input("Digite o novo número: "))
                dicionario[atualizar] = novo_numero
                print("Usuário atualizado com sucesso!")
            else:
                print("Usuário não identificado!")
        elif opcao == 4:
            deletar = input("Digite um nome para deletar: ")
            if deletar in dicionario:
                del dicionario[deletar]
                print("Usuário deletado com sucesso!")
            else:
                print("Usuário não identificado!")
        elif opcao == 5:
            print(dicionario)
        else:
            print("Opção inválida!")
    except ValueError:
        print("Digite apenas números positivos!")
