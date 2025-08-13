print('==' * 20)
print('{:^40}'.format('BANCO CEV'))
print('==' * 20)

cinquenta = vinte = dez = um = 0

while True:
    sacar = float(input('Que valor você quer sacar? R$'))

    if sacar // 50 >= 1:
        cinquenta = sacar // 50
        print(f'Total de {round(cinquenta)} cédulas de R$50')
        
    if (sacar - (cinquenta * 50)) // 20 >= 1:
        vinte =(sacar - (cinquenta * 50)) // 20
        print(f'Total de {round(vinte)} cédulas de R$20')

        
    if (sacar - (cinquenta * 50) - (vinte * 20)) // 10 >= 1:
        dez = (sacar - (cinquenta * 50) - (vinte * 20)) // 10
        print(f'Total de {round(dez)} cédulas de R$10')
        
    if (sacar - (cinquenta * 50) - (vinte * 20) - (dez * 10)) // 1 >= 1:
        um = (sacar - (cinquenta * 50) - (vinte * 20) - (dez * 10)) // 1 
        print(f'Total de {round(um)} cédulas de R$1')
    
    print('==' * 20)
    print('Volte sempre ao Banco CEV! Tenha um bom dia!')
    break
