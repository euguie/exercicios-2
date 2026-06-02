def q_94():
    def Fibonacci(termos):
        a, b = 1, 1
        print(a, b, end=" ")
        for i in range(termos - 2):
            c = a + b
            print(c, end=" >> " if i < termos - 3 else " ")
            a, b = b, c
        print(">> FIM")
    
    n = int(input("Quantos termos da sequência de Fibonacci você quer ver? "))
    Fibonacci(n)