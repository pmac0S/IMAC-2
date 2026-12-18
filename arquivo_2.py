# arquivo 2
arquivo = open("nomes.txt", "a", encoding="utf-8")
for i in range (5):
    nome = input(f"Digite o {i+1} nome: ")
    arquivo.write(nome + "\n")
arquivo.close()
