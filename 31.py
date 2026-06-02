def q_31():
    import random
    print("=== JOKENPO ===")
    print("1 - Pedra")
    print("2 - Papel")
    print("3 - Tesoura")
    
    # Jogador escolhe
    jogador = int(input("Escolha uma opção: "))
    
    # Computador sorteia
    computador = random.randint(1, 3)
    
    # Mostrar escolha do computador
    opcoes = ["", "Pedra", "Papel", "Tesoura"]
    print(f"Computador escolheu: {opcoes[computador]}")
    
    # Lógica do jogo
    if jogador == computador:
        print("Empate!")
    elif (jogador == 1 and computador == 3) or \
         (jogador == 2 and computador == 1) or \
         (jogador == 3 and computador == 2):
        print("Você venceu!")
    elif jogador >= 1 and jogador <= 3:
        print("Computador venceu!")
    else:
        print("Opção inválida!")