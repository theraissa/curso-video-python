from Pilha import *

#este trecho lê o arquivo e coloca seu conteúdo numa lista
linhas = []
f = open("teste.txt","r")

for linha in f:
    linhas.append(linha.strip())
f.close()
#fim leitura do arquivo

print(linhas)

p = criarPilha()
for tag in linhas:          #pega um elemento (tag) por vez
    if tag[1] != "/":       #tag de abertura
        empilhar(p, tag)
    else:                   #tag de fechamento
        t = topo(p)               #
        if tag[2:] == t[1:]:     # 'tag[2:]' depois do dois(2), não identifiquei pois assim vai até o final da strig
            desempilhar(p)
        else:
            print('ERRO: tag de fechamento não esperada')
            break   #ele vai encerrar de forma bruta o FOR, essa estrutura de repetição
print(p)
