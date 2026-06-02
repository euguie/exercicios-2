def q_96():
    def Media(nota1, nota2):
        return (nota1 + nota2) / 2
    
    n1 = float(input("Primeira nota: "))
    n2 = float(input("Segunda nota: "))
    print(f"Média: {Media(n1, n2):.2f}")