
num = int(input('Digite um número: '))

print('-='*10)
print('TABUADA DO {}'.format(num))
print('-='*10)

for i in range(1, 11):
    print('{} X {} = {}'.format(num, i, num*i))
print('-='*10)

