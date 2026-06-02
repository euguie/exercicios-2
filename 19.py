def q_19():
    nome = input('Qual é o seu nome?')
    nota1 = float(input('Nota 1:'))
    nota2 = float(input('Nota 2:'))
    if nota1 + nota2 > 7:
        print(f'{nome} Teve um bom aproveitamento')
    if nota1 + nota2 < 7:
        print(f'{nome} Não teve um bom aproveitamento')
