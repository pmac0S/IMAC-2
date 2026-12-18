# CRUD corrigido pelo GPT, usando tratamento de erro
dicionario = {}
while True:
    try:
        print("\n===== MENU =====")
        print("[1] - Cadastrar")
        print("[2] - Visualizar")
        print("[3] - Atualizar")
        print("[4] - Deletar")
        print("[5] - Visualizar dicionário")
        print("[0] - Sair")
        escolha = int(input("Escolha uma opção: "))
        if escolha == 0:
            print("Saindo...")
            break
        elif escolha == 1:
            nome = input("Cadastre um nome: ").strip().lower() # O .strip() serve para
            if nome == "":
                print("O nome não pode estar vazio!")
            elif nome in dicionario:
                print("Usuário já cadastrado!")
            else:
                numero = int(input("Cadastre um número: "))
                dicionario[nome] = numero
                print("Usuário cadastrado com sucesso!")

        elif escolha == 2:
            visualizar = input("Qual nome deseja visualizar: ").strip().lower()
            if visualizar in dicionario:
                print(dicionario[visualizar])
            else:
                print("Usuário não encontrado!")
        elif escolha == 3:
            atualizar = input("Qual nome deseja atualizar: ").strip().lower()
            if atualizar in dicionario:
                novo_numero = int(input("Digite um novo número: "))
                dicionario[atualizar] = novo_numero
                print("Usuário atualizado com sucesso!")
                print(dicionario)
            else:
                print("Usuário não encontrado!")
        elif escolha == 4:
            deletar = input("Digite o nome para deletar: ").strip().lower()
            if deletar in dicionario:
                del dicionario[deletar]
                print("Usuário deletado com sucesso!")
                print(dicionario)
            else:
                print("Usuário não encontrado!")
        elif escolha == 5:
            if not dicionario:
                print("Nenhum usuário cadastrado!")
            else:
                print(dicionario)
        else:
            print("Opção inválida!")
    except ValueError:
        print("Erro: digite apenas números inteiros!")
    except KeyboardInterrupt:
        print("\nPrograma interrompido pelo usuário!")
        break
