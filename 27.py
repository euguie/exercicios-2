def q_27():
    n1 = float(input('Nota 1:'))
    n2 = float(input('Nota 2:'))
    md = (n1 + n2)/2
    if md < 4.9:
        print('Reprovado')
    if md > 5.0 and md < 6.9:
        print('Recuperação')
    if md > 7.0:
        print('Aprovado')
