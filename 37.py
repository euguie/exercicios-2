def q_37():
    salario = float(input('Digite o seu salário atual:'))
    genero = input('Digite seu gênero:')
    ano = int(input('Digite quantos anos você trabalha na empresa:'))
    if genero == 'Mulher' or genero == 'mulher':
         if ano <= 15:
             novo = ano * 0.05
         if ano > 15 and ano <= 20:
             novo = ano * 0.12
         else:
             novo = ano * 0.23
             
    if genero == 'Homen' or genero =='homen':
        if ano <= 20:
            novo = ano * 0.03
        if ano > 20 and ano <=30:
            novo = ano * 0.13
        else:
            novo = ano * 0.25
            
    print(f'Seu novo salário é R${novo}')