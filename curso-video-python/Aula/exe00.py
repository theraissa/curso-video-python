from Fila import *

vencedor = 0

part = int(input('Partidas: '))

jog = criarFila()
enfileirar(jog, 'c')
enfileirar(jog, 'd')
enfileirar(jog, 'e')
l_e = 'a'
l_d = 'b'

print(jog)

for i in range(part):
    result1, result2 = input('Pontuação: ').split(" ")
    result1, result2 = int(result1), int(result2)

    if result1 > result2:
        enfileirar(jog, l_d)
        l_d = desenfileirar(jog)
        vencedor = l_e
    else:
        enfileirar(jog, l_e)
        l_e = desenfileirar(jog)
        vencedor = l_d

print(vencedor)
mostrarFila(jog)