# arquivo 3
# nomes completos
nomes_completos = []
for i in range (5):
    nome = input(f"Digite o {i+1} nome: ")
    sobrenome = input(f"Digite o {i+1} sobrenome: ")
    nomes_completos.append(f"{nome} {sobrenome}")
arquivo = open("nomes_completos.txt", "w", encoding="utf-8")
arquivo.writelines("\n" .join(nomes_completos) + "\n")
arquivo.close()
