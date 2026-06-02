def q_29():
    n = input('Digite seu nome:')
    s = int(input('Digite seu salário:'))
    a = int(input('Anos trabalhados na empresa:'))
    am1 = s + s * 0.03
    am2 = s + s * 0.125
    am3 = s + s * 0.20
    if a <= 3:
        print(f'{n}Seu aumento é de 3% e o seu novo salário é {am1}')
    if a > 3 and a < 10:
        print(f'{n} Seu aumento é de 12.5% e seu novo salário é {am2}')
    if a > 10:
        print(f'{n} Seu aumento é de 20% e seu novo salário é {am3}')