def q_59():
    maior_idade = 0
    quantidade_homens = 0
    soma_idade_homens = 0
    primeira_mulher = True
    idade_mulher_jovem = 0
    
    while True:
        idade = int(input("Idade: "))
        sexo = input("Sexo: ").upper()
        
        if idade > maior_idade:
            maior_idade = idade
        
        if sexo == "M":
            quantidade_homens += 1
            soma_idade_homens += idade
        elif sexo == "F":
            if primeira_mulher or idade < idade_mulher_jovem:
                idade_mulher_jovem = idade
                primeira_mulher = False
        
        continuar = input("Deseja continuar?: ").upper()
        if continuar == "N":
            break
    
    print(f"Maior idade lida: {maior_idade}")
    print(f"Quantidade de homens: {quantidade_homens}")
    
    if  primeira_mulher:
        print(f"Idade da mulher mais jovem: {idade_mulher_jovem}")
    else:
        print("Nenhuma mulher cadastrada")
    
    if quantidade_homens > 0:
        print(f"Média de idade dos homens: {soma_idade_homens/quantidade_homens:}")
    else:
        print("Nenhum homem cadastrado")