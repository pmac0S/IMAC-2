# arquivo de canil
nomes = []
racas = []
for i in range (5):
    nome = input(f"Digite o nome do {i+1} cachorrinho: ").lower()
    raca = input(f"Digite a raça do {i+1} cachorrinho: ").lower()
    nomes.append(nome)
    racas.append(raca)
arquivo = open("canil.txt", "w")
arquivo.writelines(f"\n{nomes} {racas}")
arquivo.close()

# # # # # # # # # # # #

# arquivo de canil
nomes = []
racas = []
for i in range (5):
    nome = input(f"Digite o nome do {i+1} cachorrinho: ").lower()
    raca = input(f"Digite a raça do {i+1} cachorrinho: ").lower()
    nomes.append(nome)
    racas.append(raca)
arquivo = open("canil.txt", "a") # "a" mantem os dados do arquivo salvos, mesmo apos fechar o terminal
for i in range(5): # linha nova acrescentada para fazer conexão nome: {nomes} raça: {racas}
    arquivo.writelines(f"\nnome: {nomes[i]}  raça: {racas[i]}") # acrescentado o [i]
arquivo.close()
