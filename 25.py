def q_25():
    sgm1 = float(input('Digite a reta 1:'))
    sgm2 = float(input('Digite a reta 2:'))
    sgm3 = float(input('Digite a reta 3:'))
    psb1 = sgm1 + sgm2
    psb2 = sgm1 + sgm3
    psb3 = sgm3 + sgm2
    if sgm1 >= psb3 or psb2 >= psb2 or sgm3 >= psb1:
        print('Não é possivel formar um triangulo')
    else:
        print('é possivel formar um triangulo')
