def q_32():
    import random
    
    print('ESCOLHA UM NÚMERO')
    
    ns = random.randint(1, 5)
    
    palpite = int(input('Escolha um número de 1 a 5: '))
    
    if palpite == ns:
        print('Você acertou')
    else:
        print(f'Errou, era {ns}')