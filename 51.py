def q_51():
    numero = 1
    menor_preco = 0
    maior_preco = 0
    
    while numero <= 8:
        produto = int(input('Digite o valor do produto:'))
        numero = numero + 1
        if produto > maior_preco:
             maior_preco = produto
        if produto > menor_preco:
             menor_preco = produto
             
    print(maior_preco)