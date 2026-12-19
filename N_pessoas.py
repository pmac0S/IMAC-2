# Listas de armazenamento
nomes = []
sobrenomes = []
idades = []

# Recebimento e validação da quantidade
while True:
    try:
        quantidade = int(input("Informe a quantidade de pessoas: "))

        if quantidade <= 0:
            raise ValueError

    except ValueError:
        print("Informe apenas números inteiros positivos.")

    else:
        break

# Cadastro das pessoas
for i in range(quantidade):

    print(f"\n--- Pessoa {i+1} ---")

    nome = input("Informe o nome: ").strip().title()
    sobrenome = input("Informe o sobrenome: ").strip().title()

    # Recebimento e validação da idade
    while True:
        try:
            idade = int(input("Informe a idade: "))

            if idade < 0:
                raise ValueError

        except ValueError:
            print("Informe uma idade inteira não negativa.")

        else:
            break

    # Armazenamento dos dados validados
    nomes.append(nome)
    sobrenomes.append(sobrenome)
    idades.append(idade)

# Escrita dos dados no arquivo
with open("N_pessoas.txt", "w", encoding="utf-8") as arquivo:

    arquivo.write(f"Há {len(nomes)} pessoas cadastradas\n")

    for i in range(len(nomes)):
        arquivo.write(f"Nome: {nomes[i]} {sobrenomes[i]} | Idade: {idades[i]}\n")

print("\nDados salvos com sucesso!")
