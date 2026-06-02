def q_75():
    vetor = [1,1]
    
    for c in range (2,16):
        proximo = vetor [-1] + vetor [-2]
        vetor.append (proximo)
        
    print (vetor)