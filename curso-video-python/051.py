
ter = int(input('Primeiro termo: '))
raz = int(input('Razão: '))

dez = ter + (ter - 1) * raz

for i in range(ter, dez, raz):
    print('{}'.format(i), end= " ->")
print('Acabou')

