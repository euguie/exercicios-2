def q_83():
    import random
    vetor = []
    
    for i in range(20):
        numero = random.randint(0,99)
        vetor.append(numero)
        
    print('Numeros gerados: ')
    print(vetor)
    
    vetor.sort()
    
    print('Numeros em ordem crescente: ')
    print(vetor)