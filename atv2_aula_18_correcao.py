# Atividade 2 da aula 18
lista = []
try:
    with open("nomes.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            lista.append(linha.strip())
except FileNotFoundError:
    pass
while True:
    print("\n===== MENU =====")
    print("[1] - Cadastrar nome")
    print("[2] - Listar nomes")
    print("[3] - Atualizar nome")
    print("[4] - Excluir nome")
    print("[5] - Sair")
    try:
        opcao = int(input("Informe a opção desejada: "))
    except ValueError:
        print("Informe apenas números inteiros!")
        continue
    if opcao == 5:
        print("Saindo...")
        break
    elif opcao == 1:
        nome = input("Digite o nome: ").strip().title()
        if not nome.replace(" ", "").isalpha():
            print("Nome inválido!")
        elif nome in lista:
            print("Usuário já cadastrado!")
        else:
            lista.append(nome)
            with open("nomes.txt", "a", encoding="utf-8") as arquivo:
                arquivo.write(nome + "\n")
            print("Nome cadastrado com sucesso!")
    elif opcao == 2:
        if not lista:
            print("Nenhum nome cadastrado!")
        else:
            for nome in lista:
                print(nome)
    elif opcao == 3:
        atualizar = input("Digite o nome que deseja atualizar: ").strip().title()
        if atualizar in lista:
            novo_nome = input("Digite o novo nome: ").strip().title()
            if not novo_nome.replace(" ", "").isalpha():
                print("Nome inválido!")
            elif novo_nome in lista and novo_nome != atualizar:
                print("Usuário já cadastrado!")
            else:
                indice = lista.index(atualizar)
                lista[indice] = novo_nome
                with open("nomes.txt", "w", encoding="utf-8") as arquivo:
                    for nome in lista:
                        arquivo.write(nome + "\n")
                print("Usuário atualizado com sucesso!")
        else:
            print("Usuário não identificado!")
    elif opcao == 4:
        excluir = input("Digite o nome que deseja excluir: ").strip().title()
        if excluir in lista:
            lista.remove(excluir)
            with open("nomes.txt", "w", encoding="utf-8") as arquivo:
                for nome in lista:
                    arquivo.write(nome + "\n")
            print("Usuário excluído com sucesso!")
        else:
            print("Usuário não identificado!")
    else:
        print("Opção inválida!")
