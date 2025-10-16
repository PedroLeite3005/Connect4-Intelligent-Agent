# 🎮 Conecta 4 — Níveis de Inteligência Artificial

Este projeto implementa três níveis de IA para o jogo **Conecta 4**, variando em **profundidade de busca**, **complexidade heurística** e **uso de otimizações** como a poda alfa-beta.

--- 

## REGRAS:
Jogador escolhe uma cor e alternam turnos. Cada ficha cai ocupando a posição livre mais baixa da coluna escolhida. Objetivo é formar primeiro uma linha de quatro fichas consecutivas da mesma cor (horizontal, diagonal ou vertical)
- Humano (vermelho) escolhe entre teclas A, S, D, F, G, H, J.
- Agente (amarelo) tem dificuldades iniciante, intermediário e profissional
### Para o nível de capacidade iniciante, deve ser implementado:
  - Algoritmo Minimax sem poda alfa-beta.
  - Profundidade de busca pequena (2 ou 3 jogadas à frente).
  - Função de avaliação heurística simples (ex.: quantidade de vitórias possíveis).
### Para o nível de capacidade intermediário, deve ser implementado:
  - Algoritmo Minimax com poda alfa-beta.
  - Profundidade intermediária (4 ou 5 jogadas à frente).
  - Função de avaliação heurística intermediária (ex.: ponderação de pontos de acordo com a quantidade de sequências parciais, como 2 ou 3 peças).
### Para o nível de capacidade profissional, deve ser implementado:
  - Algoritmo Minimax com poda alfa-beta e ordenação dos estados para maximizar a poda.
  - Profundidade maior que 6, limitada a 3 segundos por jogada.
  - Função de avaliação heurística avançada, combinando diferentes estratégias (sequências abertas, bloqueios do oponente, centralidade das peças, etc.).

---

## 🧩 Nível Iniciante
### 🔹 Algoritmo:
- **Minimax sem poda alfa-beta**
- Profundidade: **2 ou 3 jogadas à frente**

### 🔹 Heurística usada: `evaluate_simple`
Avalia o número de **vitórias possíveis** do jogador atual.

#### Exemplo de ideia:
Se uma linha de 4 posições tiver apenas peças do jogador e espaços vazios, ela é considerada uma oportunidade futura de vitória.

#### Vantagens:
- Extremamente rápida.  
- Boa para simular jogadas básicas.

#### Limitações:
- Não considera ameaças do oponente.  
- Padrões simples demais (não olha 2 ou 3 em sequência).

---

## 🧠 Nível Intermediário
### 🔹 Algoritmo:
- **Minimax com poda alfa-beta**
- Profundidade: **4 a 5 jogadas à frente**

### 🔹 Heurística usada: `evaluate_intermediate`
Baseia-se em **janelas de 4 posições** (linhas, colunas e diagonais) e atribui **pontuações diferentes** conforme a força da sequência.

#### Regras principais:
- 4 peças = +1000  
- 3 peças + 1 espaço = +50  
- 2 peças + 2 espaços = +5  
- 3 peças do oponente = -80  

Também adiciona **bônus para a coluna central**, pois controlar o meio aumenta as chances de vitória.

#### Vantagens:
- Joga de forma mais estratégica.  
- Defende melhor e tenta criar ataques duplos.

#### Limitações:
- Ainda é previsível em longas partidas.  
- Não reconhece bem vitórias imediatas fora da busca.

---

## 🧠💥 Nível Profissional
### 🔹 Algoritmo:
- **Minimax com poda alfa-beta e ordenação de nós**
- Profundidade: **6+**  
- Tempo máximo: **3 segundos por jogada**

### 🔹 Heurística usada: `evaluate_advanced`
Combina várias estratégias de avaliação:

#### Componentes:
1. **Vitória ou bloqueio imediato** (detecta jogadas que vencem ou impedem vitória do oponente).  
2. **Controle de centro** (peças no meio do tabuleiro valem mais).  
3. **Mobilidade** (mais colunas disponíveis → posição melhor).  
4. **Ameaças duplas** (situações de dois caminhos possíveis para vitória).  
5. **Penalização das chances do oponente** (subtrai parte da pontuação adversária).  

#### Vantagens:
- Adapta-se a diferentes situações.  
- Aprende padrões estratégicos (defesa e ataque simultâneos).  
- Jogadas mais “humanas” e imprevisíveis.

#### Limitações:
- Mais lento, exige tempo de processamento.  
- Complexo de ajustar os pesos da função.

---

## 📊 Comparativo Resumido

| Nível          | Algoritmo                | Profundidade | Heurística                  | Tempo por jogada | Inteligência |
|----------------|--------------------------|---------------|-----------------------------|------------------|---------------|
| Iniciante      | Minimax (sem poda)       | 2–3           | Vitórias possíveis simples  | < 0.1s           | 🟢 Baixa      |
| Intermediário  | Minimax + Alfa-Beta      | 4–5           | Sequências parciais + centro| ~0.5s            | 🟡 Média      |
| Profissional   | Alfa-Beta + Ordenação    | 6+ (≤3s)      | Avançada (bloqueios, centro, forks) | ≤3s  | 🔴 Alta        |