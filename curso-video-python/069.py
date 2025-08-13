print('--' * 20)
print('CADASTRE UMA PESSOA')
print('--' * 20)

maior = man = woman = 0

while True:
    idade = int(input('Idade: '))
    
    sexo = ' '
    while sexo not in 'MF':
        sexo = str(input('Sexo: [M/F] ')).strip().upper()[0]
    
    if sexo == 'M':
        man += 1
    
    if idade < 20 and sexo == 'F':
        woman += 1
    
    if idade >= 18:
        maior += 1
       
    contin = ' '
    while contin not in 'SN':
        contin = str(input('Quer continuar? [S/N] ')).strip().upper()[0]
    if contin == 'N':
            break        
print(f'Total de pessoas com mais de 18 anos: {maior}')
print(f'Ao todo temos {man} homens cadastrados')
print(f'E temos {woman} mulheres com menos de 20 anos.')