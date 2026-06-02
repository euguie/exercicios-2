def q_91():
    def Maior(a, b):
        if a > b:
            print(f"{a} é maior que {b}")
        elif b > a:
            print(f"{b} é maior que {a}")
        else:
            print("Os dois valores são iguais")
    
    v1 = int(input("Digite o primeiro valor: "))
    v2 = int(input("Digite o segundo valor: "))
    Maior(v1, v2)