def q_8():
    metros = float(input ('digite uma distância: '))
    km= metros/1000
    hm= metros/100
    dam= metros/10
    dm= metros*10
    cm = metros*100
    mm = metros*1000
    print (f'A distâcia de {metros}m corresponde a:')
    print (f'{km} KM')
    print (f'{hm} HM')
    print (f'{dam} DAM')
    print (f'{dm} DM')
    print (f'{cm} CM')
    print (f'{mm} MM')