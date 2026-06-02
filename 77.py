def q_77():
    nomes = []
    for pessoa in range (7):
        nome = input('Digite seu nome: ')
        nomes.append(nome)
    
    print('Nomes na ordem inversa: ')
    
    for posicao in range(6,-1,-1):
        print(nomes[posicao])