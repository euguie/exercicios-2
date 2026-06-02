def q_35():
    carro = input('Seu carro é popular ou de luxo?')
    dias = float(input('quantos dias foram percorridos?'))
    km = float(input('quantos Km foram percorridos?'))
    
    psbl1 = km * 0.2
    psbl2 = km * 0.3
    
    psbl3 = km * 0.1
    psbl4 = km * 0.25
    
    #se seu carro for popular
    if carro == 'popular':
        
        if km <= 100:
            km1 = (dias * 90) + (psbl1)
        else:
            km1 = (dias * 90) + (psbl3)
            print (km1)
         
    # se seu carro for de luxo
    if carro == 'luxo' or carro == 'Luxo':
        if km <= 200:
            km2 = (dias * 150) + (psbl2)
        else:
            km2 = (dias * 150) + (psbl4)
            print(km2)
