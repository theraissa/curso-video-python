
num1, num2 = (map(int, input('Digite dois números:').split(" ")))
num = 0

while num != 5:
    print('''\033[1;36m[1]-> Somar
[2]-> Multiplicar
[3]-> Maior
[4]-> Novos Números
[5]-> Sair do Progama\033[m''')
    num = int(input('Qual é a sua opção: '))

    if num == 1:
        soma = num1 + num2
        print('{} + {} = {}'.format(num1, num2, soma))

    elif num == 2:
        multi = num1 * num2
        print('{} x {} = {}'.format(num1, num2, multi))

    elif num == 3:
        if num1 > num2:
            print('Entre {} e {}, o maior valor é {}'.format(num1, num2, num1))
        else:
            print('Entre {} e {}, o maior valor é {}'.format(num1, num2, num2))

    elif num == 4:
        print('Informe os números novamente... ')
        num1, num2 = (map(int, input('Digite dois números:').split(" ")))

print('-=' * 10)
print('Saiu do Programa')