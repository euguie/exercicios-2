def q_82():
    notas = []
    soma = 0
    
    for x in range(10):
        nota = float(input('Digite a nota:'))
        notas.append(nota)
        soma += nota
        
    media = soma/10
    
    print(f'Media da turma: {media}')
    print('Alunos acima da média:')
    
    for x in range(10):
        if notas[x] > media:
            print (x)
            
    maior = max(notas)
    
    print(f'Maior nota: {maior}')
    print('Posições da maior nota: ')
    
    for x in range(10):
        if notas[x] == maior:
            print(x)