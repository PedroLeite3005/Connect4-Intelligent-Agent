import numpy as np

# Constantes do jogo
ROWS = 6
COLS = 7
WIN_N = 4
CELL = 80

# Mapeamento de teclas do humano para colunas
KEY_TO_COL = {'A':0,'S':1,'D':2,'F':3,'G':4,'H':5,'J':6}

#---------------------------------------------------
# Função para criar um novo tabuleiro
def create_board():
    return np.zeros((ROWS, COLS), dtype=int)

#---------------------------------------------------
# Função para imprimir o tabuleiro no console com cores
def print_board(board):
    RED = "\033[91m"
    YELLOW = "\033[93m"
    RESET = "\033[0m"

    print("\nTabuleiro atual:")
    for r in range(ROWS):
        linha = ""
        for c in range(COLS):
            if board[r][c] == 0:
                linha += ". "
            elif board[r][c] == 1:
                linha += f"{RED}0{RESET} "
            else:
                linha += f"{YELLOW}0{RESET} "
        print(linha)
    print('A S D F G H J\n')

#---------------------------------------------------
# Função para soltar a peça na coluna
def drop_piece(board, col, piece):
    for r in range(ROWS - 1, -1, -1):
        if board[r][col] == 0:
            board[r][col] = piece
            return True
    return False  # Coluna cheia

#---------------------------------------------------
# Função para obter movimentos válidos
def valid_moves(board):
    return [c for c in range(COLS) if board[0][c] == 0]

#---------------------------------------------------
# Função para verificar se o jogo terminou
def is_terminal(board):
    return check_win(board, 1) or check_win(board, 2) or len(valid_moves(board)) == 0

#---------------------------------------------------
# Função para verificar vitória
def check_win(board, piece):
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS-3):
            if all(board[r][c+i] == piece for i in range(WIN_N)):
                return True
    # Vertical
    for c in range(COLS):
        for r in range(ROWS-3):
            if all(board[r+i][c] == piece for i in range(WIN_N)):
                return True
    # Diagonal /
    for r in range(3, ROWS):
        for c in range(COLS-3):
            if all(board[r-i][c+i] == piece for i in range(WIN_N)):
                return True
    # Diagonal \
    for r in range(ROWS-3):
        for c in range(COLS-3):
            if all(board[r+i][c+i] == piece for i in range(WIN_N)):
                return True
    return False

#---------------------------------------------------
# Função para a jogada do jogador humano
def player_move(board):
    while True:
        move = input("Escolha uma coluna (A, S, D, F, G, H, J): ").upper()
        if move in KEY_TO_COL:
            col = KEY_TO_COL[move]
            if drop_piece(board, col, 1):  # 1 = humano (vermelho)
                break
            else:
                print("Coluna cheia, tente outra.")
        else:
            print("Entrada inválida, tente novamente.")
