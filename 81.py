def q_81():
    idades = []
    soma = 0
    maior = 0
    
    for posicao in range(8):
        idade = int(input('Digite a idade: '))
        idades.append(idade)
        soma = soma + idade
        
    media = soma / 8
    
    print('Media das idades:', media)
    print('Posições com pessoas maiores de 25 anos: ')
    for posicao in range(8):
        if idades[posicao] > 25:
            print(posicao)
            
    print('Maior idade digitada:media ')
    print('Posições da maior idade:')
    for posicao in range(8):
        if idades[posicao] == maior:
            print(posicao)