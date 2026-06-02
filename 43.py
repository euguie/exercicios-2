def q_43():
    inicio = int(input('Digite o número para contagem regressiva:'))
     
    while inicio >= 1:
        if inicio % 4 == 0:
            print([inicio], end=" ")
        else:    
            print(inicio, end=" ")
        
        inicio = inicio - 1
             
    
    print('Acabou!')