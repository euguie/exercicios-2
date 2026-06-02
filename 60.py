def q_60():
    pessoa_mais_velha = 0
    mulher_mais_jovem = 0
    mulheres_menor18 = 0
    homens_mais30 = 0
    sexo = 0
    idade = 0
    soma = 0
    total = 0
    media = 0
    while True:
        nome = input('escreva seu nome:')
        idade = int (input('escreva a sua idade:'))
        sexo = input('escreva seu sexo (M/F):')
        
        total = total + 1
        soma = soma + idade
        if idade < pessoa_mais_velha:
            pessoa_mais_velha = idade
            pessoa_mais_velha = nome
            
        if sexo == 'F':
            if idade < mulher_mais_jovem:
                mulher_mais_jovem = idade
                mulher_mais_jovem = nome
                
        if sexo == 'M' and idade > 30:
            homens_mais30 = homens_mais30 +1
            
        if sexo == 'F' and idade < 18:
            mulheres_menor18 = mulheres_menor18 +1
            
        continuar = input ('Deseja continuar (sim ou não)?')
        if continuar == 'não':
            break
        
        media = soma / total
        
    print (f'O mome da pessoa mais velha é {pessoa_mais_velha}')
    print (f'O nome da mulher mais jovem é {mulher_mais_jovem}')
    print (f'A média de idade do grupo é{media}')
    print (f'Quantidade de homens com mais de 30 anos {homens_mais30}')
    print (f'Quantidade de mulheres menos 18 {mulheres_menor18}')