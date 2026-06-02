def q_93():
    def Contador(inicio, fim, incremento):
        for i in range(inicio, fim + 1, incremento):
            print(i, end=" >> ")
        print("FIM")
    
    inicio = int(input("Início: "))
    fim = int(input("Fim: "))
    incremento = int(input("Incremento: "))
    Contador(inicio, fim, incremento)