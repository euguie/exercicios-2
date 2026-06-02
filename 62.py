def q_62():
    soma = 0
    total = 0
    pessoas_mais_21 = 0
    continuar = 0
    while True:
        idade = int(input('Digite a sua idade:'))
        
        soma = soma + idade
        total = total + 1
        
        if idade >= 21:
            pessoas_mais_21 = pessoas_mais_21 + 1
            continuar = input ('Deseja continuar?')
            
        if continuar == 'não':
            break
        media = soma / total
        
    print (f'idades digitadas: {total}')
    print (f'Média de idades digitadas:{soma}')
    print (f'pessoas com mais de 21 anos:{pessoas_mais_21}')