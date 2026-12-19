# nomes em listas
nomes = []
sobrenomes = []
idades = []
while True:
    quantidade = int(input("informe a quantidade de pessoas: "))
    if quantidade <=0:
        print("Informe um número positivo maior que zero")
        continue
    else:
        break
for i in range (quantidade):
    nome = input(f"Informe o {i+1} nome: ").strip().title().isalpha()
    nomes.append(nome)
    sobrenome = input(f"Informe o {i+1} sobrenome: ").strip().title().isalpha()
    sobrenomes.append(sobrenome)
    idade = int(input("Informe a idade: "))
    idades.append(idade)
with open("novo.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write(f"Há {quantidade} de pessoas cadastradas\n")
    for i in range(quantidade):
        arquivo.write(f"Nome: {nomes[i]} {sobrenomes[i]}: {idades[i]}\n")
