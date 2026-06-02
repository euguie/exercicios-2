def q_52():
    numero = 1
    maior_idade = 0
    menor_idade = 0
    maior_18= 0
    menor_5 = 0
    idade2 = 0
    while numero <= 10:
        idade = int(input('Digite sua idade:'))
        numero = numero + 1
        idade2 += idade
        if idade >= 18:
            maior_18 = maior_18 + 1
        if idade <= 5:
            menor_5 = menor_5 - 1
    
    print(idade2)
    print(maior_18)
    print(menor_5)