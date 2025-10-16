import math
import random
import numpy as np
from game_utils import ROWS, COLS, WIN_N, valid_moves, is_terminal, check_win, drop_piece

#---------------------------------------------------
# HEURÍSTICA SIMPLES (nível iniciante)
# - Conta quantas "linhas possíveis de vitória" o agente ainda pode formar.
#---------------------------------------------------
def heuristic_simple(board, piece):
    """
    Heurística melhorada para nível iniciante.
    Combina várias estratégias básicas para melhor avaliação.
    """
    opp = 1 if piece == 2 else 2
    score = 0
    
    # 1. Centralidade - colunas do meio são mais valiosas
    center_cols = [2, 3, 4]  # Colunas centrais
    for c in center_cols:
        for r in range(ROWS):
            if board[r][c] == piece:
                score += 3  # Bônus por ocupar centro
    
    # 2. Avaliar janelas de 4 posições
    score += evaluate_windows(board, piece, opp)
    
    # 3. Penalizar jogadas que ajudam o oponente
    score -= evaluate_windows(board, opp, piece) * 0.5
    
    return score

def evaluate_windows(board, piece, opp):
    """
    Avalia janelas de 4 posições e atribui pontuações baseadas na força da sequência.
    """
    score = 0
    
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS-3):
            window = [board[r][c+i] for i in range(WIN_N)]
            score += evaluate_window(window, piece, opp)
    
    # Vertical
    for c in range(COLS):
        for r in range(ROWS-3):
            window = [board[r+i][c] for i in range(WIN_N)]
            score += evaluate_window(window, piece, opp)
    
    # Diagonal /
    for r in range(3, ROWS):
        for c in range(COLS-3):
            window = [board[r-i][c+i] for i in range(WIN_N)]
            score += evaluate_window(window, piece, opp)
    
    # Diagonal \
    for r in range(ROWS-3):
        for c in range(COLS-3):
            window = [board[r+i][c+i] for i in range(WIN_N)]
            score += evaluate_window(window, piece, opp)
    
    return score

def evaluate_window(window, piece, opp):
    """
    Avalia uma janela de 4 posições e retorna pontuação baseada na força da sequência.
    """
    score = 0
    piece_count = window.count(piece)
    opp_count = window.count(opp)
    empty_count = window.count(0)
    
    # Se tem peça do oponente, não pode formar linha
    if opp_count > 0:
        return 0
    
    # Pontuação baseada no número de peças do jogador
    if piece_count == 4:
        score += 1000  # Vitória
    elif piece_count == 3 and empty_count == 1:
        score += 50   # Quase vitória
    elif piece_count == 2 and empty_count == 2:
        score += 10   # Sequência de 2
    elif piece_count == 1 and empty_count == 3:
        score += 1    # Sequência de 1
    
    return score

#---------------------------------------------------
# ALGORITMO MINIMAX (sem poda alfa-beta)
# Profundidade pequena (2 ou 3)
#---------------------------------------------------
def minimax(board, depth, piece):
    """
    Algoritmo minimax melhorado para nível iniciante.
    Considera vitórias/derrotas imediatas e usa heurística melhorada.
    """
    opp = 1 if piece == 2 else 2
    valid_cols = valid_moves(board)
    
    # Verificar vitória/derrota imediata
    if check_win(board, piece):
        return (None, 10000)  # Vitória do agente
    elif check_win(board, opp):
        return (None, -10000)  # Derrota do agente
    
    if depth == 0 or not valid_cols:
        return (None, heuristic_simple(board, piece))
    
    best_score = -math.inf
    best_col = random.choice(valid_cols) if valid_cols else 0
    
    for col in valid_cols:
        # Criar uma cópia profunda do tabuleiro usando numpy
        new_board = np.copy(board)
        drop_piece(new_board, col, piece)
        
        # Verificar se esta jogada resulta em vitória imediata
        if check_win(new_board, piece):
            return (col, 10000)  # Vitória imediata!
        
        # Avaliar esta jogada
        score = minimax(new_board, depth-1, piece)[1]
        
        if score > best_score:
            best_score = score
            best_col = col
    
    return best_col, best_score

#---------------------------------------------------
# Função principal para jogada do agente iniciante
#---------------------------------------------------
def iniciante_move(board):
    """
    Faz a jogada do agente iniciante usando minimax sem poda alfa-beta.
    Profundidade: 2 ou 3 jogadas à frente.
    """
    valid_cols = valid_moves(board)
    if not valid_cols:
        return 0  # Fallback se não há colunas válidas
    
    # Usar minimax para escolher a melhor jogada
    depth = 2  # Profundidade pequena para nível iniciante
    col, score = minimax(board, depth, 2)  # 2 = agente (amarelo)
    
    # Garantir que a coluna escolhida é válida
    if col not in valid_cols:
        col = random.choice(valid_cols)
    
    return col