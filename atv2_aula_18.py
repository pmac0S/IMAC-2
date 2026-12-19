# atividade 2 da aula 18
lista = []
while True:
    print("\n=== MENU ===")
    print("[1] - Cadastrar nome")
    print("[2] - Listar nomes")
    print("[3] - Atualizar nome")
    print("[4] - Excluir nome")
    print("[0] - Sair")
    opcao = int(input("Informe a opção desejada: "))
    if opcao == 0:
        print("Saindo...")
        break
    elif opcao == 1:
        nome = input("Digite o nome: ").lower().strip().isalpha()
        if nome == nome in lista:
            print("Usuário já cadastrado")
        else:
            lista.append(nome)
            print("Nome cadastrado com sucesso!")
    elif opcao == 2:
        print(lista)
    elif opcao == 3:
        atualizar = input("Digite o nome que deseja atualizar: ")
        if atualizar in lista:
            del atualizar[lista]
            novo_nome = input("Digite o novo nome: ")
            lista.append(novo_nome)
            print("Usuário atualizado com sucesso!")
        else:
            print("Usuário não identificado!")
    elif opcao == 4:
        excluir = input("Digite o nome que deseja excluir: ")
        if excluir in lista:
            del excluir[lista]
            print("Usuário excluido com sucesso!")
        else:
            print("Usuário não identificado!")
    else:
        print("Opção inválida!")
with open("nomes.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(lista)
