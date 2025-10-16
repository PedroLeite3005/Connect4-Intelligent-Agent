import time
from game_utils import create_board, print_board, player_move, drop_piece, check_win, is_terminal
from IA.iniciante import iniciante_move, heuristic_simple
from IA.intermediario import intermediario_move, evaluate_intermediate
from IA.profissional import profissional_move, evaluate_advanced

#---------------------------------------------------
# Função para escolher o nível de dificuldade
#---------------------------------------------------
def escolher_nivel():
    """Permite ao usuário escolher o nível de dificuldade da IA"""
    print("🎮 Conecta 4 - Escolha o Nível de Dificuldade")
    print("=" * 50)
    print("1. 🟢 Iniciante - Minimax sem poda alfa-beta (profundidade 2)")
    print("2. 🟡 Intermediário - Minimax com poda alfa-beta (profundidade 4)")
    print("3. 🔴 Profissional - Minimax com poda alfa-beta e ordenação (profundidade 6+)")
    print("=" * 50)
    
    while True:
        try:
            escolha = input("Escolha o nível (1, 2 ou 3): ").strip()
            if escolha == "1":
                return "iniciante", iniciante_move, heuristic_simple
            elif escolha == "2":
                return "intermediario", intermediario_move, evaluate_intermediate
            elif escolha == "3":
                return "profissional", profissional_move, evaluate_advanced
            else:
                print("❌ Opção inválida! Escolha 1, 2 ou 3.")
        except KeyboardInterrupt:
            print("\n👋 Saindo do jogo...")
            exit()

#---------------------------------------------------
# Funcionamento
#---------------------------------------------------
if __name__ == "__main__":
    # Escolher nível de dificuldade
    nivel, agente_move, heuristic_func = escolher_nivel()
    
    # Criar tabuleiro e iniciar jogo
    board = create_board()
    print_board(board)
    print(f"🎮 Conecta 4 - Nível {nivel.title()}")
    print("Você é o jogador vermelho (1), o agente é amarelo (2)")

    while True:
        # Jogada do humano
        print("\n🔴 Sua vez:")
        player_move(board)
        print_board(board)
        
        # Verificar vitória do humano
        if check_win(board, 1):
            print("🎉 Parabéns! Você venceu!")
            break
        
        # Verificar empate
        if is_terminal(board):
            print("🤝 Empate!")
            break
        
        # Jogada do agente com medição de tempo e heurística
        print(f"\n🟡 Vez do agente {nivel}:")
        
        # Medir tempo de processamento
        start_time = time.time()
        col = agente_move(board)
        end_time = time.time()
        processing_time = end_time - start_time
        
        # Calcular heurística do estado atual
        current_heuristic = heuristic_func(board, 2)  # 2 = agente (amarelo)
        
        # Mostrar informações do agente
        print(f"⏱️  Tempo de processamento: {processing_time:.3f}s")
        print(f"🧠 Heurística atual: {current_heuristic}")
        print(f"🎯 Agente jogou na coluna {col}")
        
        drop_piece(board, col, 2)  # 2 = agente (amarelo)
        print_board(board)
        
        # Verificar vitória do agente
        if check_win(board, 2):
            print("🤖 O agente venceu!")
            break
        
        # Verificar empate
        if is_terminal(board):
            print("🤝 Empate!")
            break
