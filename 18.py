def q_18():
    ano = int(input('Qual ano você nasceu?'))
    idade = ano - 2026
    if ano > 16:
        print('pode votar')
    if ano < 16:
        print('não pode votar')
