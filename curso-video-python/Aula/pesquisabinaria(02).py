def pesquisa_binaria(lista, termo):
    inicio = 0
    fim = len(lista) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        print(lista[meio])
        if lista[meio] == termo: # verifica se é o do meio e retorna
            return meio  # segunda forma de retornar o valor pelo return
        elif lista[meio] > termo:
            fim = meio - 1 # menos um porque não vamos mais mexer nessa variavel
        else:
            inicio = meio + 1
    return "Não Foi Localizado"

#este trecho lê o arquivo texto e coloca seu conteudo numa lista
lista = []
f = open("palavras.txt", "r")
for linha in f:
	lista.append(linha.strip())
f.close()
#fim de leitura do arquivo



#lista = ["ABC", "BCD", "CDE", "DEF", "EFG", "FGH", "GHI", "HIJ", "IJK", "JKL"]

pos = pesquisa_binaria(lista, "A")
print(pos)
pos = pesquisa_binaria(lista, "OTORRINOLARINGOLOGISTA")
print(pos)
pos = pesquisa_binaria(lista, "GREMIO")
print(pos)
