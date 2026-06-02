def q_50():
    import random
    contador = 1
    maior_que_5 = 0
    divisivel_por_3 = 0
    #gerar vinte números inteiros entre 1 e 10 
    
    while contador <= 20:
        es = random.randint(0, 10)
        print(es, end =" ")
        
        if es >= 5:
            maior_que_5 = maior_que_5 + 1
            
        if es % 3 == 0:
            divisivel_por_3 = divisivel_por_3 + 1
            
        contador = contador + 1
        
        
    print()
    print(maior_que_5)
    print(divisivel_por_3)     