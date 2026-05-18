import random

tabuleiro = []
for i in range(3):
    linha = []
    for j in range(3):
        linha.append(" ")
    tabuleiro.append(linha)

def mostraTabuleiro():
    for i in range(3):
        print(tabuleiro[i][0] + " | " + tabuleiro[i][1] + " | " + tabuleiro[i][2])
        if (i != 2):
            print("-" * 9)

def espacoLivre(linha, coluna):
    if tabuleiro[linha][coluna] == " ":
        return True
    else:
        return False

print("--- JOGO DA VELHA ---")
modo = int(input("Digite 1 para jogar contra o Computador ou 2 para Dois Jogadores: "))

jogadas = 0
vez_do_jogador = "X"

while True:
    mostraTabuleiro()
    
    if vez_do_jogador == "X":
        print("Vez do Jogador X:")
        chuteL = int(input("Digite a linha (1, 2 ou 3): ")) - 1
        chuteC = int(input("Digite a coluna (1, 2 ou 3): ")) - 1
        
    else:
        print("Vez do Jogador O:")
        
        if modo == 2:
            chuteL = int(input("Digite a linha (1, 2 ou 3): ")) - 1
            chuteC = int(input("Digite a coluna (1, 2 ou 3): ")) - 1
            
        else: 
            chuteL = random.randint(0, 2)
            chuteC = random.randint(0, 2)
            
    if espacoLivre(chuteL, chuteC) == True:
        tabuleiro[chuteL][chuteC] = vez_do_jogador
        jogadas += 1
        
        if vez_do_jogador == "X":
            vez_do_jogador = "O"
        else:
            vez_do_jogador = "X"
            
    else:
        if vez_do_jogador == "X" or modo == 2:
            print("Lugar ocupado! Tente novamente em um espaço vazio.")
        continue
        
    if jogadas == 9:
        break

mostraTabuleiro()
print("O jogo acabou! Não há mais espaços.")