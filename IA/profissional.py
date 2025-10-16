import math
import random
import numpy as np
import time
from game_utils import ROWS, COLS, WIN_N, valid_moves, is_terminal, check_win, drop_piece

#---------------------------------------------------
# HEURÍSTICA AVANÇADA (nível profissional)
# - Combina várias estratégias de avaliação
# - Detecta vitórias/bloqueios imediatos, controle de centro, mobilidade, ameaças duplas
#---------------------------------------------------
def evaluate_advanced(board, piece):
    """
    Heurística avançada para nível profissional.
    Combina várias estratégias de avaliação conforme especificado no README.
    """
    opp = 1 if piece == 2 else 2
    score = 0
    
    # 1. Vitória ou bloqueio imediato
    score += check_immediate_threats(board, piece, opp)
    
    # 2. Controle de centro (peças no meio do tabuleiro valem mais)
    score += evaluate_center_control(board, piece)
    
    # 3. Mobilidade (mais colunas disponíveis → posição melhor)
    score += evaluate_mobility(board, piece)
    
    # 4. Ameaças duplas (situações de dois caminhos possíveis para vitória)
    score += evaluate_double_threats(board, piece, opp)
    
    # 5. Penalização das chances do oponente
    score -= evaluate_opponent_threats(board, opp, piece) * 0.7
    
    return score

def opponent_has_immediate_win(board, opp):
    """
    Retorna True se o oponente tiver algum lance que vence imediatamente.
    """
    from game_utils import valid_moves, drop_piece, check_win
    import numpy as np
    for col in valid_moves(board):
        tb = np.copy(board)
        drop_piece(tb, col, opp)
        if check_win(tb, opp):
            return True
    return False

def check_immediate_threats(board, piece, opp):
    """
    Detecta jogadas que vencem ou impedem vitória do oponente.
    """
    score = 0
    valid_cols = valid_moves(board)
    
    for col in valid_cols:
        # Testar jogada do jogador atual
        test_board = np.copy(board)
        drop_piece(test_board, col, piece)
        if check_win(test_board, piece):
            score += 10000  # Vitória imediata!
        
        # Testar jogada do oponente
        test_board = np.copy(board)
        drop_piece(test_board, col, opp)
        if check_win(test_board, opp):
            score += 5000   # Bloquear vitória do oponente!
    
    return score

def evaluate_center_control(board, piece):
    """
    Controle de centro - peças no meio do tabuleiro valem mais.
    """
    score = 0
    center_cols = [2, 3, 4]  # Colunas centrais
    
    for c in center_cols:
        for r in range(ROWS):
            if board[r][c] == piece:
                # Bônus maior para colunas mais centrais
                if c == 3:  # Coluna central
                    score += 10
                else:  # Colunas adjacentes ao centro
                    score += 5
    
    return score

def evaluate_mobility(board, piece):
    """
    Mobilidade - mais colunas disponíveis → posição melhor.
    """
    valid_cols = valid_moves(board)
    return len(valid_cols) * 2  # Bônus por ter mais opções

def evaluate_double_threats(board, piece, opp):
    """
    Ameaças duplas - situações de dois caminhos possíveis para vitória.
    """
    score = 0
    valid_cols = valid_moves(board)
    
    # Para cada coluna válida, contar quantas ameaças ela cria
    for col in valid_cols:
        test_board = np.copy(board)
        drop_piece(test_board, col, piece)
        
        # Contar quantas sequências de 3 peças são criadas
        threats = count_threats(test_board, piece)
        if threats >= 2:
            score += threats * 100  # Bônus por múltiplas ameaças
    
    return score

def count_threats(board, piece):
    """
    Conta quantas sequências de 3 peças (ameaças) existem no tabuleiro.
    """
    count = 0
    
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS-3):
            window = [board[r][c+i] for i in range(WIN_N)]
            if window.count(piece) == 3 and window.count(0) == 1:
                count += 1
    
    # Vertical
    for c in range(COLS):
        for r in range(ROWS-3):
            window = [board[r+i][c] for i in range(WIN_N)]
            if window.count(piece) == 3 and window.count(0) == 1:
                count += 1
    
    # Diagonal /
    for r in range(3, ROWS):
        for c in range(COLS-3):
            window = [board[r-i][c+i] for i in range(WIN_N)]
            if window.count(piece) == 3 and window.count(0) == 1:
                count += 1
    
    # Diagonal \
    for r in range(ROWS-3):
        for c in range(COLS-3):
            window = [board[r+i][c+i] for i in range(WIN_N)]
            if window.count(piece) == 3 and window.count(0) == 1:
                count += 1
    
    return count

def evaluate_opponent_threats(board, opp, piece):
    """
    Avalia as ameaças do oponente para penalizar posições ruins.
    """
    return count_threats(board, opp)

#---------------------------------------------------
# ALGORITMO MINIMAX COM PODA ALFA-BETA E ORDENAÇÃO DE NÓS
# Profundidade: 6+ jogadas à frente
# Tempo máximo: 3 segundos por jogada
#---------------------------------------------------
def minimax_professional(board, depth, alpha, beta, maximizing, piece, start_time, max_time=3.0):
    """
    Algoritmo minimax profissional com poda alfa-beta e ordenação de nós.
    Profundidade: 6+ jogadas à frente.
    Tempo máximo: 3 segundos por jogada.
    """
    # Verificar tempo limite
    if time.time() - start_time > max_time:
        return (None, evaluate_advanced(board, piece))
    
    opp = 1 if piece == 2 else 2
    valid_cols = valid_moves(board)
    
    # Verificar vitória/derrota imediata
    if check_win(board, piece):
        return (None, 100000)  # Vitória do agente
    elif check_win(board, opp):
        return (None, -100000)  # Derrota do agente
    
    if depth == 0 or not valid_cols:
        return (None, evaluate_advanced(board, piece))
    
    # Ordenação de nós para maximizar a poda alfa-beta
    if maximizing:
        # Ordenar colunas por heurística (melhores primeiro)
        col_scores = []
        for col in valid_cols:
            test_board = np.copy(board)
            drop_piece(test_board, col, piece)
            score = evaluate_advanced(test_board, piece)
            col_scores.append((col, score))
        
        # Ordenar por score decrescente
        col_scores.sort(key=lambda x: x[1], reverse=True)
        ordered_cols = [col for col, _ in col_scores]
        
        best_score = -math.inf
        best_col = ordered_cols[0] if ordered_cols else 0
        
        for col in ordered_cols:
            # Verificar tempo limite
            if time.time() - start_time > max_time:
                break
                
            # Criar uma cópia profunda do tabuleiro
            new_board = np.copy(board)
            drop_piece(new_board, col, piece)
            
            # Verificar vitória imediata
            if check_win(new_board, piece):
                return (col, 100000)  # Vitória imediata!
            
            if opponent_has_immediate_win(new_board, opp):
                score = -9999
            else: #recursão
                score = minimax_professional(new_board, depth-1, alpha, beta, False, piece, start_time, max_time)[1]
            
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
        best_col = valid_cols[0] if valid_cols else 0
        
        for col in valid_cols:
            # Verificar tempo limite
            if time.time() - start_time > max_time:
                break
                
            # Criar uma cópia profunda do tabuleiro
            new_board = np.copy(board)
            drop_piece(new_board, col, opp)
            
            # Verificar derrota imediata
            if check_win(new_board, opp):
                return (col, -100000)  # Derrota imediata!
            
            # Recursão
            score = minimax_professional(new_board, depth-1, alpha, beta, True, piece, start_time, max_time)[1]
            
            if score < best_score:
                best_score = score
                best_col = col
            
            # Poda alfa-beta
            beta = min(beta, score)
            if beta <= alpha:
                break  # Poda alfa
        
        return best_col, best_score

#---------------------------------------------------
# Função principal para jogada do agente profissional
#---------------------------------------------------
def profissional_move(board):
    """
    Faz a jogada do agente profissional usando minimax com poda alfa-beta e ordenação.
    Profundidade: 6+ jogadas à frente.
    Tempo máximo: 3 segundos por jogada.
    """
    valid_cols = valid_moves(board)
    if not valid_cols:
        return 0  # Fallback se não há colunas válidas
    
    # Verificar vitória imediata primeiro
    for col in valid_cols:
        test_board = np.copy(board)
        drop_piece(test_board, col, 2)
        if check_win(test_board, 2):
            return col
    
    # Verificar bloqueio de vitória do oponente
    for col in valid_cols:
        test_board = np.copy(board)
        drop_piece(test_board, col, 1)
        if check_win(test_board, 1):
            return col
    
    # Usar minimax profissional
    start_time = time.time()
    depth = 6  # Profundidade profissional (6+ jogadas à frente)
    alpha = -math.inf
    beta = math.inf
    
    col, score = minimax_professional(board, depth, alpha, beta, True, 2, start_time, max_time=3.0)
    
    # Garantir que a coluna escolhida é válida
    if col not in valid_cols:
        col = random.choice(valid_cols)
    
    # Mostrar tempo de processamento
    elapsed_time = time.time() - start_time
    print(f"⏱️  Tempo de processamento: {elapsed_time:.2f}s")
    
    return col
