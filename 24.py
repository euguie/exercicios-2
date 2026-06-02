def q_24():
    dst = int(input('Qual a distância que você deseja percorrer em km?'))
    valor1= 0.50 * dst
    valor2 = 0.45 * dst
    if dst > 200:
        print(f'O valor da sua viagem é R${valor2}')
    else:
        print(f'O valor da sua viagem é R${valor1}')
        