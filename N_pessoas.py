nomes = []
sobrenomes = []
idades = []

# Validação da quantidade
while True:
    try:
        quantidade = int(input("Informe a quantidade de pessoas: "))

        if quantidade <= 0:
            raise ValueError

    except ValueError:
        print("Informe apenas números inteiros acima de zero!")

    else:
        break

# Cadastro de pessoas
for i in range(quantidade):

    print(f"\n===== Pessoa {i+1} =====")

    # Validação do nome
    while True:
        nome = input("Informe o nome: ").strip().title()

        if nome.replace(" ", "").isalpha():
            break
        else:
            print("Nome inválido! Informe apenas letras.")

    # Validação do sobrenome
    while True:
        sobrenome = input("Informe o sobrenome: ").strip().title()

        if sobrenome.replace(" ", "").isalpha():
            break
        else:
            print("Sobrenome inválido! Informe apenas letras.")

    # Validação da idade
    while True:
        try:
            idade = int(input("Informe a idade: "))

            if idade < 0:
                raise ValueError

        except ValueError:
            print("Informe uma idade inteira e não negativa!")

        else:
            break

    # Armazenamento dos dados
    nomes.append(nome)
    sobrenomes.append(sobrenome)
    idades.append(idade)

# Escrita no arquivo
with open("N_pessoas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(f"Há {quantidade} pessoas cadastradas\n")

    for i in range(quantidade):
        arquivo.write(f"Nome: {nomes[i]} {sobrenomes[i]} | Idade: {idades[i]}\n")

print("\nDados salvos com sucesso!")
