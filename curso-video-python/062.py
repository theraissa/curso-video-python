ter = int(input('Infome o primeiro termo: '))
raz = int(input('Informe a razão da PA: '))

cont = 1
termo = ter
total = 0
mais = 10

while mais != 0:
    total = total + mais
    while cont <= total:
        print('{} -> '.format(termo), end=" ")
        termo += raz
        cont += 1
    print('PAUSA')
    mais = int(input('Quantos termos você quer mostrar a mais?'))
print('Progressão finalizada com {} termos mostrados'.format(total))
