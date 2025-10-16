import math
import random
import numpy as np
from game_utils import ROWS, COLS, WIN_N, valid_moves, is_terminal, check_win, drop_piece

#---------------------------------------------------
# HEURÍSTICA INTERMEDIÁRIA (nível intermediário)
# - Baseia-se em janelas de 4 posições com pontuações diferentes
# - Considera sequências parciais e bloqueios do oponente
#---------------------------------------------------
def evaluate_intermediate(board, piece):
    """
    Heurística intermediária para nível intermediário.
    Baseia-se em janelas de 4 posições com pontuações diferentes conforme a força da sequência.
    """
    opp = 1 if piece == 2 else 2
    score = 0
    
    # 1. Bônus para coluna central (controlar o meio aumenta chances de vitória)
    center_col = COLS // 2  # Coluna 3 (meio)
    for r in range(ROWS):
        if board[r][center_col] == piece:
            score += 10  # Bônus por ocupar centro
    
    # 2. Avaliar janelas de 4 posições
    score += evaluate_windows_intermediate(board, piece, opp)
    
    return score

def evaluate_windows_intermediate(board, piece, opp):
    """
    Avalia janelas de 4 posições com pontuações específicas conforme especificado no README.
    """
    score = 0
    
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS-3):
            window = [board[r][c+i] for i in range(WIN_N)]
            score += evaluate_window_intermediate(window, piece, opp)
    
    # Vertical
    for c in range(COLS):
        for r in range(ROWS-3):
            window = [board[r+i][c] for i in range(WIN_N)]
            score += evaluate_window_intermediate(window, piece, opp)
    
    # Diagonal /
    for r in range(3, ROWS):
        for c in range(COLS-3):
            window = [board[r-i][c+i] for i in range(WIN_N)]
            score += evaluate_window_intermediate(window, piece, opp)
    
    # Diagonal \
    for r in range(ROWS-3):
        for c in range(COLS-3):
            window = [board[r+i][c+i] for i in range(WIN_N)]
            score += evaluate_window_intermediate(window, piece, opp)
    
    return score

def evaluate_window_intermediate(window, piece, opp):
    """
    Avalia uma janela de 4 posições com pontuações específicas conforme README:
    - 4 peças = +1000
    - 3 peças + 1 espaço = +50
    - 2 peças + 2 espaços = +5
    - 3 peças do oponente = -80
    """
    score = 0
    piece_count = window.count(piece)
    opp_count = window.count(opp)
    empty_count = window.count(0)
    
    # Se tem peça do oponente, não pode formar linha
    if opp_count > 0:
        # Penalizar se o oponente tem 3 peças (ameaça de vitória)
        if opp_count == 3 and empty_count == 1:
            score -= 80  # Bloquear ameaça do oponente
        return score
    
    # Pontuação baseada no número de peças do jogador (conforme README)
    if piece_count == 4:
        score += 1000  # Vitória
    elif piece_count == 3 and empty_count == 1:
        score += 50    # Quase vitória
    elif piece_count == 2 and empty_count == 2:
        score += 5     # Sequência de 2
    
    return score

#---------------------------------------------------
# ALGORITMO MINIMAX COM PODA ALFA-BETA
# Profundidade: 4 a 5 jogadas à frente
#---------------------------------------------------
def minimax_alpha_beta(board, depth, alpha, beta, maximizing, piece):
    """
    Algoritmo minimax com poda alfa-beta para nível intermediário.
    Profundidade: 4 a 5 jogadas à frente.
    """
    opp = 1 if piece == 2 else 2
    valid_cols = valid_moves(board)
    
    # Verificar vitória/derrota imediata
    if check_win(board, piece):
        return (None, 10000)  # Vitória do agente
    elif check_win(board, opp):
        return (None, -10000)  # Derrota do agente
    
    if depth == 0 or not valid_cols:
        return (None, evaluate_intermediate(board, piece))
    
    if maximizing:
        # Maximizando para o agente
        best_score = -math.inf
        best_col = random.choice(valid_cols) if valid_cols else 0
        
        for col in valid_cols:
            # Criar uma cópia profunda do tabuleiro
            new_board = np.copy(board)
            drop_piece(new_board, col, piece)
            
            # Verificar vitória imediata
            if check_win(new_board, piece):
                return (col, 10000)  # Vitória imediata!
            
            # Recursão
            score = minimax_alpha_beta(new_board, depth-1, alpha, beta, False, piece)[1]
            
            if score > best_score:
                best_score = score
                best_col = col
            
            # Poda alfa-beta
            alpha = max(alpha, score)
            if beta <= alpha:
                break  # Poda beta
        
        return best_col, best_score
    else:
        # Minimizando para o oponente
        best_score = math.inf
        best_col = random.choice(valid_cols) if valid_cols else 0
        
        for col in valid_cols:
            # Criar uma cópia profunda do tabuleiro
            new_board = np.copy(board)
            drop_piece(new_board, col, opp)
            
            # Verificar derrota imediata
            if check_win(new_board, opp):
                return (col, -10000)  # Derrota imediata!
            
            # Recursão
            score = minimax_alpha_beta(new_board, depth-1, alpha, beta, True, piece)[1]
            
            if score < best_score:
                best_score = score
                best_col = col
            
            # Poda alfa-beta
            beta = min(beta, score)
            if beta <= alpha:
                break  # Poda alfa
        
        return best_col, best_score

#---------------------------------------------------
# Função principal para jogada do agente intermediário
#---------------------------------------------------
def intermediario_move(board):
    """
    Faz a jogada do agente intermediário usando minimax com poda alfa-beta.
    Profundidade: 4 a 5 jogadas à frente.
    """
    valid_cols = valid_moves(board)
    if not valid_cols:
        return 0  # Fallback se não há colunas válidas
    
    # Usar minimax com poda alfa-beta
    depth = 4  # Profundidade intermediária (4 jogadas à frente)
    alpha = -math.inf
    beta = math.inf
    col, score = minimax_alpha_beta(board, depth, alpha, beta, True, 2)  # 2 = agente (amarelo)
    
    # Garantir que a coluna escolhida é válida
    if col not in valid_cols:
        col = random.choice(valid_cols)
    
    return col
