def q_34():
    imc1 = float(input('Digite seu peso:'))
    imc2 = float(input('Digite sua altura:'))
    imc = imc1 / (imc2 **2)
    if imc < 18.5 :
        print('você está abaixo do peso:')
    if imc > 18.5 and imc < 25:
        print('peso ideal')
    if imc > 25 and imc< 30:
        print('sobrepeso')
    if imc >30 and imc < 40:
        print('obesidade')
    if imc > 40:
        print('obesidade mórbida')