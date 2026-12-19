# arquivo de canil
nomes = []
racas = []
for i in range (5):
    nome = input(f"Digite o nome do {i+1} cachorrinho: ").lower()
    raca = input(f"Digite a raça do {i+1} cachorrinho: ").lower()
    nomes.append(nome)
    racas.append(raca)
with open ("canil.txt", "w", encoding="utf-8") as arquivo:
    for i in range(5): # linha nova acrescentada para fazer conexão nome: {nomes} raça: {racas}
        arquivo.writelines(f"nome: {nomes[i]}  raça: {racas[i]}") # acrescentado o [i]
