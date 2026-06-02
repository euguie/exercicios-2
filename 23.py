def q_23():
    nome = input('Digite seu nome:')
    sexo = input('Digite seu sexo:')
    valor = int(input('Digite o valor da sua compra:'))
    Homen = valor - valor * 0.05
    Mulher = valor - valor *0.13
    if  sexo == 'Homen':
        print(f'O valor final da sua compra é {Homen}')
    if sexo == 'Mulher':
        print(f'O valor final da sua compra é {Mulher}')
