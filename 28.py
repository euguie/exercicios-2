def q_28():
    l = float(input('Digite a largura:'))
    c = float(input('Digite o comprimento:'))
    cl = l * c
    if cl < 100:
        print('Terreno popular')
    if cl > 100 and cl < 500:
        print(' Terreno Master')
    if cl > 500:
        print('Terreno vip')