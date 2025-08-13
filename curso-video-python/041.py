from datetime import date

ano = int(input('Informe o ano de seu nascimento: '))
atual = date.today().year

idade = atual - ano
print('O atleta tem {} anos.'.format(idade))

if idade <= 9:
    print('Sua atual categoria é MIRIM.')

elif idade <= 14:
    print('Sua atual categoria é INFANTIL.')

elif idade <= 19:
    print('Sua atual categoria é JÚNIOR.')

elif idade <= 25:
   print('Sua atual categoria é SÊNIOR.')

else:
    print('Sua atual categoria é MASTER.')

