num = 0

while True:
    num = int(input('Quer ver a tabuada de qual valor? '))
    
    if num < 0:
        break

    print('__' * 20)     
    for i in range(1, 11):
        print(f'{num} X {i} = {num * i}')
    print('__' * 20)
    
print('PROGRAMA TABUADA ENCERRADO. Volte sempre!')       