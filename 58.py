def q_58():
    contador = 0
    n1 = 0
    quantos_alunos= 0
    media_alunos = 0
    al = 0
    
    while True:
        n11 = int(input('Digite sua idade:'))
        al += n11
        quantos_alunos += 1
        
        if n11 == 999:
            break
    
    media = al/ quantos_alunos
    
    print(quantos_alunos)
    print(media)