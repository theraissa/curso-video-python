
peso, altura = input('Informe seu peso e altura: ').split(" ")
peso, altura = float(peso), float(altura)

imc = peso / (altura ** 2)

print('O seu IMC é {:.1f}'.format(imc))

if imc < 18.5:
    print('Abaixo do Peso')

elif imc < 25:
    print('Peso Ideal')

elif imc < 30:
    print('Sobrepeso')

elif imc < 40:
    print('Obesidade')

else:
    print('Obesidade Mórbida')