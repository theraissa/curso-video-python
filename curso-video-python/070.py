print('--' * 20)
print('LOJA SUPER BARATÃO')
print('--' * 20)

total = maior_valor = preço_barato = preço_anterior = 0
produto_barato = ' '

while True:
    produto = str(input('Nome do Produto: '))
    preço_atual = float(input('Preço: R$ '))
    
    total += preço_atual
    
    if preço_atual >= 1000:
        maior_valor += 1
    
    if preço_anterior <= 0:
        preço_anterior += 1
        preço_barato = preço_atual
        produto_barato = produto
        
    if preço_atual <= preço_barato:
        preço_barato = preço_atual
        produto_barato = produto
    
    start = ' '
    while start not in 'NS':
        start = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    
    if start == 'N':
        print('{:-^40}'.format(' FIM DO PROGRAMA '))
        break
    
print(f'O total da compra foi R${total:.2f}')
print(f'Temos {maior_valor} produtos custando mais de R$1000.00')
print(f'O produto mais barato foi {produto_barato} que custa {preço_barato:.2f}')