def q_55():
    import random
    contador= 0 
    
    while contador < 4:
        ns = random.randint(1, 10)
        contador += 1
         
        palpite = int(input('Escolha um número de 1 a 10: '))
    
        if palpite == ns:
            print('Você acertou')
        else:
            print(f'Errou, era {ns}')
            
        if contador == 4:
            break
    
