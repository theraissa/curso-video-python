print('=-=' * 20)
print('VAMOS JOGAR PAR OU ÍMPAR')
print('=-=' * 20)

from random import randint

vitoria = 0

while True:
    num = int(input('Diga um valor: '))
    computer = randint(0, 11)
    soma = num + computer
    
    tipo = ' '
    while tipo not in 'PI':
        tipo = str(input('Par ou Ímpar? [P/I] ')).strip().upper()[0]
    
    print(f'Você jogou {num} e o computador {computer}. Total de {soma}', end = ' ')
    print('DEU PAR' if soma % 2 == 0 else 'DEU ÍMPAR')
    
    if tipo == 'P':
        if soma % 2 == 0:
            print('Você VENCEU!')
            vitoria += 1
        else:
            print('Você PERDEU')
            break
    elif tipo == 'I':
        if soma % 2 == 1:
            print('Você VENCEU')
        else:
            print('Você PERDEU')
            break
    
    print('Vamos jogar novamente...')
print(f'GAME OVER! Você venceu {vitoria} vezes.')