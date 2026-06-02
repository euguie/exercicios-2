def q_98():
    
    def SuperSomador(inicio, fim):
        soma = 0
        for i in range(inicio, fim + 1):
            soma += i
        return soma
    
    inicio = int(input("Início: "))
    fim = int(input("Fim: "))
    print(f"SuperSomador({inicio}, {fim}) = {SuperSomador(inicio, fim)}")