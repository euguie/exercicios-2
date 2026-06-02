def q_45():
    vl1 = int(input('Digite o primeiro valor:'))
    vl2 = int(input('Digite o último valor:'))
    vl3 = int(input('Digite o incremento:'))
    
    if vl1< vl2:
        while vl1 <= vl2:
            print(vl1, end = " ")
            vl1 = vl1 + vl3
    else:
        while vl2 <= vl1:
            print(vl1, end = " ")
            vl1 = vl1 - vl3
    
    print('Acabou!')