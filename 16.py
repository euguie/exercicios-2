def q_16():
    quantidade = int(input('Quantidade cigarros fumados por dia:'))
    tempo = int(input('Quantidade de anos fumados:'))
    tempo1 = tempo * 365
    rdv = quantidade * tempo1 * 10
    rdv1 = rdv /144
    print(f'O fumante perdera {rdv1} dias de vida')