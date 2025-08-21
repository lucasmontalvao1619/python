secreto = 7
tentativas = 0

for i in range(1, 11): 
    jogo = int(input(f"Tentativa {i}: Digite um número entre 1 e 10: "))
    tentativas += 1

    if jogo == secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        break
    else:
        print("Errado! Tente novamente.")

else:
    print(f"Suas tentativas acabaram! O número secreto era {secreto}.")