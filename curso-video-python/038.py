
num1, num2 = input('Informe dois números:').split(" ")
num1, num2 = int(num1), int(num2)

if num1 > num2:
    print('\033[1;35mO PRIMEIRO valor é maior')

elif num1 < num2:
    print('\033[1;36mO SEGUNDO valor é maior')

else:
    print('Não existe valor maior, os dois são iguais')
