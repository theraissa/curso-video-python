cont = 0
soma = 0

for i in range(1, 501):
    if i % 3 == 0:
        cont = cont + 1
        soma = soma + i
print(' soma de todos os {} valores solicitados é {}'.format(cont, soma))
