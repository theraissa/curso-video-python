def pesquisa_binaria(lista, termo):
    inicio = 0
    fim = len(lista) - 1

    while inicio <= fim:
        meio = (inicio + fim) // 2
        if lista[meio] == termo: # verifica se é o do meio e retorna
            return meio  # segunda forma de retornar o valor pelo return
        elif lista[meio] > termo:
            fim = meio - 1 # menos um porque não vamos mais mexer nessa variavel
        else:
            inicio = meio + 1
    return "Não Foi Localizado"


lista = ["ABC", "BCD", "CDE", "DEF", "EFG", "FGH", "GHI", "HIJ", "IJK", "JKL"]

pos = pesquisa_binaria(lista, "IJK")
print(pos)
pos = pesquisa_binaria(lista, "FFF")
print(pos)

