from time import sleep
from random import randint

print('''Suas opções:
[0] PEDRA
[1] PAPEL
[2] TESOURA''')

jog = int(input('Qual é a sua jogada? '))

itens = ('Pedra', 'Papel', 'Tesoura')
computer = randint(0, 2)

print('-=' *10)
print('Computador jogou {}'.format(itens[computer]))
print('Jogador jogou {}'.format(itens[jog]))
print('-=' *10)

print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
sleep(1)

if computer == 0:
    if jog == 0:
        print('EMPATE')
    elif jog == 1:
        print('JOGADOR VENCE')
    elif jog == 2:
        print('COMPUTADOR VENCE')
    else:
        print('JOGADA INVÁLIDA')

if computer == 1:
    if jog == 0:
        print('COMPUTADOR VENCE')
    elif jog == 1:
        print('EMPATE')
    elif jog == 2:
        print('JOGADOR VENCE')
    else:
        print('JOGADA INVÁLIDA')

if computer == 2:
    if jog == 0:
        print('JOGADOR VENCE')
    elif jog == 1:
        print('COMPUTADOR VENCE')
    elif jog == 2:
        print('EMPATE')
    else:
        print('JOGADA INVÁLIDA')
