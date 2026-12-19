nomes = []
sobrenomes = []
idades = []

try:
    quantidade = int(input("Informe a quantidade de pessoas: "))
    if quantidade < 0:
        raise ValueError
except ValueError:
    print("Informe apenas números positivos")

else:
    for i in range(quantidade):
        nome = input(f"Informe o {i+1} nome: ").title()
        nomes.append(nome)
        sobrenome = input(f"Informe o {i+1} sobrenome: ").title()
        sobrenomes.append(sobrenome)
        try:
            idade = int(input("Informe a idade: "))
            idades.append(idade)
        except ValueError:
            print("Informe apenas números positivos.")
with open("N_pessoas.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(f"Há {quantidade} pessoas cadastradas\n")
    for i in range(quantidade):
        arquivo.write(f"Nome: {nomes[i]} {sobrenomes[i]}: {idades[i]}\n")
arquivo.close()
