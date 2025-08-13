r1, r2, r3 = list(map(float, input('Digite três lados: ').split(" ")))

if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2:
    print('Os segmentos acima PODEM FORMAR um triângulo ', end='')

    if r1 == r2 and r2 == r3:
        print('EQUILÁTERO!')

    elif r1 != r2 != r3 != r1:
        print('ESCALENO!')

    elif r1 == r2 or r1 == r3 and r3 != r2 != r1:
        print('ISÓSCELES!')
else:
    print('Os segmentos acima NÃO PODEM FORMAR triângulo!')
