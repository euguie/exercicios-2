def q_36():
    horas = float(input('Horas de atividade esse mês:'))
    
    if horas <= 10:
        gnh = (horas * 2) * 0.05
    if horas > 10 and horas <= 20:
        gnh = (horas * 5) * 0.05
    if horas > 20:
        gnh = (horas * 10)* 0.05
        
    print (f'Seus ganhos este mês foi de R${gnh}')