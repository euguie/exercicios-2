def q_92():
    def ParOuImpar(numero):
        if numero % 2 == 0:
            print(f"{numero} é PAR")
        else:
            print(f"{numero} é ÍMPAR")
    
    num = int(input("Digite um número: "))
    ParOuImpar(num)