def q_79():
    numeros = []
    
    for valor in range(10):
        numero = int(input('Digite um numero: '))
        numeros.append(numero)
        
    print('Numeros pares digitados: ')
    
    for posicao in range (10):
        if (numeros[posicao]) % 2 == 0:
            print("numero:", numeros[posicao], "Posição:", posicao)