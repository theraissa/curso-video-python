from datetime import date
menor = 0
maior = 0

for i in range(1, 8):
    ano = int(input('Em que ano a {}ª pessoa nasceu? '.format(i)))
    dataAtual = date.today().year
    idade = dataAtual - ano

    if idade >= 18:
        maior += 1
        print('MAIOR DE IDADE')
        print('Nasceu em {} e tem {} anos'.format(ano, idade))
    else:
        menor += 1
        print('MENOR DE IDADE')
        print('Nasceu em {} e tem {} anos'.format(ano, idade))

print('Ao todo tivemos {} pessoas maiores de idade'.format(maior))
print('E também tivemos {} pessoas menores de idade'.format(menor))