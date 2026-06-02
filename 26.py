def q_26():
    n1 = int(input('Digite o primeiro valor:'))
    n2 = int(input('Digite o segundo valor:'))
    if n1 > n2:
        print('O primeiro valor é o maior')
    if n1 < n2:
        print('O segundo valor é o maior')
    if n1 == n2:
        print('Não existe valor maior, os dois são iguais')