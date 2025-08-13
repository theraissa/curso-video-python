print('~~' * 15)
print('Sequência de Fibonacci')
print('~~' * 15)

termos = int(input('Quantos termos você quer mostrar? '))

cont = 0
f1 = f2 = 0

while cont != termos:
    cont += 1

    if cont == 1 or cont == 2:
       f1 = 1
       f2 = 0
       f = f1 + f2

    else:
        if f2 >= 0:
            f2 = f1

        if f1 >= 0:
            f1 = f
            
        f = f1 + f2
        
    print('{} ->'.format(f), end=' ')
print('FIM')