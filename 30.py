def q_30():
    l1 = int(input('Digite a reta 1:'))
    l2 = int(input('Digite a reta 2:'))
    l3 = int(input('Digite a reta 3:'))
    if l1 == l2 == l3:
        print('È possivel formar um triângulo equilátero')
    elif l1 == l2 or l1 == l3 or l2 == l3:
        print('È possivel formar um triângulo isósceles:')
    else:
        print('È possivel formar um trângulo escaleno:')