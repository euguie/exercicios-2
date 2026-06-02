def q_78():
    numeros = []
    for valor in range(15):
        numero = int(input('Digite um numero: '))
        numeros.append(numero)
        
    print('Veotr completo: ')
    print(numeros)
    
    print('Posição dos Multiplos de 10: ')
    
    for posicao in range(10):
        if (numeros[posicao]) % 10 == 0:
            print(posicao)