
nota1, nota2 = input('Informe suas notas: ').split(" ")
nota1, nota2 = float(nota1), float(nota2)

media = (nota1 + nota2)//2
print('Tirando {} e {}, a média do aluno é {:.1f}.'.format(nota1, nota2, media))

if media < 5.0:
    print('O aluno está REPROVADO.')

elif 5 >= media < 6.9:
    print('O aluno está em RECUPERAÇÃO.')

elif media > 7.0:
    print('O aluno está APROVADO!')