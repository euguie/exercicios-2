def q_49():
    vl1 = 0
    vl2 = 0
    tentativa = 0
    while True:
        n1 = int(input('Digite um número:'))
        if n1 %2 == 0:
            vl1 += 1
        else:
            vl2 += 1
        tentativa += 1  
        if tentativa == 6:
             break
        
    print(f'Tem {vl1} valores pares')
    print(f'Tem {vl2} valores impa')