def q_33():
    v = float(input('Digite o valor da casa:'))
    s = float(input('Digite o valor do salário:'))
    a = float(input('Digite em quantos anos você vai pagar:'))
    meses = a * 12
    prestacao = v / meses
    limite = s * 0.30
    print(f' Para pagar uma casa de {v} em {a} anos')
    print(f'a prestação será de R${prestacao}.')
    if prestacao <= limite:
        print ('Empréstimo CONCEDIDO!')
    else:
        print('Empréstimo NEGADO! A prestação excede 30% do seu salário.')