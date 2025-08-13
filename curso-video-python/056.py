somaIdade = 0
mediaIdade = 0
contF = 0
velho = 0
nomeVelho = 0

for i in range(1, 5):
    print('--' * 5, '{}° PESSOA'.format(i), '--' * 5)
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    sexo = input('Sexo [M/F]: ').upper().strip()

    if idade != 0: # média de idade do grupo
        somaIdade += idade
    mediaIdade = somaIdade / i

    if velho < idade and sexo == 'M': # homem mais velho
        velho = idade
        nomeVelho = nome

    if idade < 20 and sexo == 'F': # mulheres com menos de 20 anos
        contF += 1

print('A média de idade do grupo é de {:.1f}'.format(mediaIdade))
print('O homem mais velho tem {} anos e se chama {}'.format(velho, nomeVelho))
print('Ao todo são {} mulheres com menos de 20 anos'.format(contF))


