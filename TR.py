import random

def jogo_adivinhacao():
    print("🎲 Bem-vindo ao Jogo de Adivinhação!")
    print("Tente adivinhar o número secreto entre 1 e 100.")
    
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    max_tentativas = 10
    
    while tentativas < max_tentativas:
        entrada = input(f"\nTentativa {tentativas + 1} de {max_tentativas}. Digite seu palpite: ")
        
        # Validação da entrada: não vazia e número inteiro entre 1 e 100
        if entrada.strip() == "":
            print("Entrada vazia! Por favor, digite um número entre 1 e 100.")
            continue
        
        if not entrada.isdigit():
            print("Valor inválido! Por favor, digite apenas números inteiros.")
            continue
        
        palpite = int(entrada)
        if palpite < 1 or palpite > 100:
            print("Número fora do intervalo! Digite um número entre 1 e 100.")
            continue
        
        tentativas += 1
        
        if palpite == numero_secreto:
            print(f"🎉 Parabéns! Você acertou o número secreto {numero_secreto} em {tentativas} tentativas!")
            break  # Sai do loop se acertar
        elif palpite < numero_secreto:
            print("Tente um número maior!")
        else:
            print("Tente um número menor!")
    else:
        # Esse else pertence ao while e só roda se o loop terminar sem break
        print(f"\n😞 Suas tentativas acabaram! O número secreto era {numero_secreto}. Boa sorte na próxima!")
    
    print("\nFim do jogo. Obrigado por jogar!")

if __name__ == "__main__":
    jogo_adivinhacao()
