# arquivo 4
# feito com dicionario
dicionario = {}
for i in range(5):
    nome = input(f"Digite o {i+1} nome: ")
    sobrenome = input(f"Digite o {i+1} sobrenome: ")
    dicionario[nome]=sobrenome
arquivo = open("nomes.txt", "w", encoding="utf-8")
for nome, sobrenome in dicionario.items(): # linha completamente nova
    arquivo.write(f"{nome} {sobrenome}\n")
arquivo.close()
