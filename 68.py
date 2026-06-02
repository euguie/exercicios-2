def q_68():
    qnt_mulheres = 0
    qnt_homens_mais100 = 0
    soma_peso_mulheres = 0
    maior_peso_homens = 0
    
    for i in range (1, 9):
        print (f"\n----- {i} pessoa---")
        sexo = input ("Sexo (M/F): ")
        peso  = float (input("Peso (kg): "))
    
        if sexo == "F":
            qnt_mulheres += 1
            soma_peso_mulheres += peso
        else:
            if peso > 100:
                qnt_homens_mais100 += 1
            if peso > maior_peso_homens:
                maior_peso_homens = peso
    print (f"Mulheres cadastradas:{qnt_mulheres}")
    print (f"Homens com mais de 100kg:{qnt_homens_mais100}")
    
    if qnt_mulheres > 0:
        print (f'Média de peso das mulheres:{soma_peso_mulheres/qnt_mulheres}kg')
    else:
        print( "Nenhuma mulhez cadastrada")
    if maior_peso_homens > 0:
        print (f"Maior peso entre os homens: {maior_peso_homens} kg")