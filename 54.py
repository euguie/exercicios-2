def q_54():
    contador = 0
    media_altura = 0
    pessoas_mais_90 = 0
    media = 0
    pessoas_menos_50 = 0
    pessoas_maior_100 = 0
    
    while contador < 7:
        contador = contador + 1
    
        peso = float(input('Diga sua peso: '))
        altura = float(input('Diga seu altura: '))
        
        if peso >= 90:
            pessoas_mais_90 = pessoas_mais_90 + peso
        
        if peso <= 50 and altura <= 1.60:
            pessoas_menos_50 = pessoas_menos_50 + peso
            
        if peso >= 100 and altura <= 1.90:
            pessoas_maior_100 = pessoas_maior_100 + peso
        
        media_altura = media_altura + altura
    
    media = media_altura / 7
    print(f'Média de altura do grupo:{media_altura}')
    print(f'Pessoas pesam mais de 90Kg : {pessoas_mais_90}')
    print(f'Pessoas que pesam menos de 50Kg e menos de 1.60m:{pessoas_menos_50}')
    print(f'Pessoas que medem mais de 1.90m pesam mais de 100Kg: {pessoas_maior_100}')