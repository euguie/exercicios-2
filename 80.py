def q_80():
    import random
    lista = []
    for i in range(30):
        numero = random.randint(1,15)
        lista.append(numero)
        
    print(lista)
    
    chave = int(input('Digite um numero de 1 a 15: '))
    contador = 0
    
    print('A chave foi encontrada nas posições: ')
    
    for i in range(30):
        if lista[i] == chave:
            contador += 1
    
    print(f'O numero {chave} apareceu {contador} vez')