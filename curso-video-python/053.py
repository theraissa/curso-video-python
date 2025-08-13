
frase = str(input('Digite uma frase: ')).strip().upper()
palavras = frase.split()  #Aqui foi separado em uma lista
junto = ''.join(palavras) #Aqui foi juntado tudo em uma só string
inverso = ''

for letra in range(len(junto) - 1, -1, -1): # Aqui invertemos
    inverso += junto[letra]
print('O inverso de {} é {}'.format(junto, inverso))

if inverso == junto:
    print('Temos um palíndromo! ')
else:
    print('a frase digitada não é um palíndromo!')
