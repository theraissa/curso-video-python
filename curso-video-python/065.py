num = cont = soma = maior = menor = 0
fim = ''

while fim != 'N':
    num = int(input('Digite um número: '))
    
    cont += 1
    soma += num

    if cont == 1:
        maior = menor = num

    else:
        if num > maior:
            maior = num
        if num < menor:
            menor =  num
    
    fim = input('Quer continuar? [S/N] ').upper().strip()
media = soma / cont
print('Você digitou {} números e a média foi {:.2f}'.format(cont, media))
print('O maior valor foi {} e o menor foi {}'.format(maior, menor))