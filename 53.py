def q_53():
    contador = 0
    contador_homens = 0
    soma_idades = 0
    contador_mulheres = 0
    soma_idades_homens = 0
    mnulheres_maior_de_20 = 0
    
    
    while contador < 5:
        contador = contador + 1
    
        sexo = input('Diga o sexo: ')
        idade = int(input('Diga a idade: '))
        
        if sexo == 'h':
            contador_homens = contador_homens + 1
            soma_idades_homens = soma_idades_homens + idade
            
        elif sexo == 'm':
            contador_mulheres= contador_mulheres + 1
            if idade > 20:
                mnulheres_maior_de_20 = mnulheres_maior_de_20 + 1
        
        soma_idades = soma_idades + idade
    
    media = soma_idades / 5
    media_idade_homens = soma_idades_homens / contador_homens
        
    print(f'Quantos homens foram cadastrados: {contador_homens}')
    print(f'Quantas mulheres foram cadastradas: {contador_mulheres}')
    print(f'A média de idade do grupo: {media}')
    print(f'A média de idade dos homens: {media_idade_homens}')
    print(f'Mulheres COM mais de 20 anos: {mnulheres_maior_de_20}')