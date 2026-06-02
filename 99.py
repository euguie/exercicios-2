def q_99():
    def Potencia(base, expoente):
        return base ** expoente
    
    base = int(input("Base: "))
    expoente = int(input("Expoente: "))
    print(f"{base}^{expoente} = {Potencia(base, expoente)}")