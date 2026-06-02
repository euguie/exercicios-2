def q_63():
    soma = 0
    total = 0
    pares = 0
    menor = 0
    media = 0
    while True:
        numero = int(input('Digite um número:'))
        
        soma = soma + numero
        total = total + 1
        
        if total == 1:
            menor = numero
            
        if numero < menor:
            menor = numero
            
        if numero % 2 == 0:
            pares = pares + 1
            continuar = input('Deseja continuar?')
            
        if continuar == 'não':
            break
        
        media = soma / total
        
    print (soma)
    print (menor)
    print (media)
    print (pares)