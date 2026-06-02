def q_85():
    nomes = []
    sexos = []
    salarios = []
    
    for posicao in range(5):
        nome = input('Digite seu nome: ')
        sexo = input('Digite seu sexo(M/F): ')
        salario = int(input('Digite seu salário: '))
        
        nomes.append(nome)
        sexos.append(sexo)
        salarios.append(salario)
        
    print("Funcionárias que ganham mais de R$5 mil: ")
    
    for posicao in range(5):
        if sexo[posicao] == "F" and salarios [posicao] > 5000:
            print(nomes[posicao], "-", salarios[posicao])