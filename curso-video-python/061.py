ter = int(input('Infome o primeiro termo: '))
raz = int(input('Informe a razão da PA: '))

cont = 1

while cont != 11:
    dez = ter + (cont - 1) * raz
    cont += 1
    print('{}'.format(dez), end=" ->")
    
print('Acabou')