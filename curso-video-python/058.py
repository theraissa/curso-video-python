from random import randint
num = randint(0, 10)

print('''Sou seu computador...
Acabei de pensar em um número entre 0 e 10.
Será que vocÊ consegue adivinhar qual foi?''')

num = randint(1, 10)
number = 0
cont = 0

while number != num:
    number = int(input('Qual é seu palpite? '))
    cont += 1

    if num < number:
        print('Menos... Tente mais uma vez')
    else:
        print('Mais... Tente mais uma vez')

print('Acertou com {} tentativas. Parabéns'.format(cont))