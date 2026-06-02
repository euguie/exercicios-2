def q_97():
    def Maior(a, b, c):
        return max(a, b, c)
    
    n1 = int(input("Primeiro número: "))
    n2 = int(input("Segundo número: "))
    n3 = int(input("Terceiro número: "))
    print(f"O maior número é: {Maior(n1, n2, n3)}")