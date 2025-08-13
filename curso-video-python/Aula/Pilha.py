def criarPilha():
    return []

def empilhar(p, valor):
    p.append(valor)
#uma função sem retorno, não precisa do return

def desempilhar(p):
    return p.pop()

#.pop() é uma função que remove da lista uma variavel especifica ou a
#ultima caso não esteja informando

def mostrarPilha(p):
    print(p)

def topo(p):
    return p[-1]

def pilhaVazia(p):
    if len(p) == 0:
        return True
    return False

### PROGRAMA TESTE

#fila = criarPilha()

#insercao(fila, 10)
#insercao(fila, 11)
#exclusao(fila) # retira o que ta em primeiro na fila
#insercao(fila, 12)
#insercao(fila, 13)

#mostrar(fila)