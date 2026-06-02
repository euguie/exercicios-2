def q_17():
    velocidade = float(input('Qual a velocidade do carro em kim/h?'))
    if velocidade > 80:
        print('multado, vaolor a pagar R${multa}')
    if velocidade < 80:
        print('você não foi multado')
    multa = velocidade * 5 
        