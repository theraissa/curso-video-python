total = float(input('Valor da sua compra:R$ '))

print('''FORMAS DE PAGAMENTO:
[1] à vista dinheiro/cheque
[2] à vista no cartão
[3] em até 2x no cartão
[4] 3x ou mais no cartão''')

pag = int(input('Informe a forma de pagamento: '))
result = 0

if pag == 1:
    result = total - (total * 0.10)
    print('O total de sua compra:R${:.2f}'.format(result))

elif pag == 2:
    result = total - (total * 0.05)
    print('O total de sua compra:R${:.2f}'.format(result))

elif pag == 3:
    result = total / 2
    print('O total de sua compra ficou:R${:.2f}'.format(total))
    print('O valor das parcelas ficou:R$ {:.2f} em 2x'.format(result))

else:
    result = total + (total * 0.20)
    print('O total de sua compra ficou:R${:.2f}'.format(result))
    print('O valor das parcelas ficou:R$ {:.2f} em 3x'.format((result)/3))

print('Sua compra de R${:.2f} vai custar R${:.2f} no final.'.format(total, result))
