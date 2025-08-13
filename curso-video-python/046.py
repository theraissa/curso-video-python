from time import sleep

for i in range(10, -1, -1):
    print('\033[0;031m{}'.format(i))
    sleep(1)

print('-='*10)
print('\033[1;35mFELIZ ANO NOVO!!!')
print('-='*10)
