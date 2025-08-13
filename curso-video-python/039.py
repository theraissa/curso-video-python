from datetime import date

falta = passou = 0

ano = int(input('Informe o ano de seu nascimento:'))

atual = date.today().year
idade = atual - ano
print('Quem nasceu em {}, tem {} ano(s), em {}.'.format(ano, idade, atual))

if idade == 18:
    print('O momento EXATO para se alistar ao Serviço Militar.')

elif idade < 18:
    falta = 18 - idade
    print('Faltam {} ano(s) para se alistar ao Serviço Militar.'.format(falta))

else:
    passou = idade - 18
    print('''Passou do tempo de se alistar ao Serviço Militar,
tem {} ano(s) que já deveria ter se alistado.'''.format(passou))

