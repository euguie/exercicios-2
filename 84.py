def q_84():
    nomes = []
    idades = []
    
    for numeros in range(9):
        nome = input('Digite seu nome: ')
        idade = int(input('Digite sua idade: '))
        
        nomes.append(nome)
        idades.append(idade)
    
    print('Pessoas menores de idade: ')
    for numero in range(9):
        if idades[numero] < 18:
            print(nomes[numero], "-", idades [numero], 'anos')