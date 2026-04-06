# Mapa 13 — Grafos

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**GRAFOS**

---

## Ramos e sub-pontos

### Ramo 1 — Definição e Terminologia
- Conjunto de **nós (vértices)** + **arcos (arestas)**
- **Grau**: quantidade de arcos em um nó
- **Caminho**: sequência de arcos entre dois nós
- **Ordem**: quantidade total de vértices

### Ramo 2 — Tipos de Grafos
- **Dirigido (dígrafo)**: arestas com **direção**
- **Não-dirigido**: arestas **sem direção**
- **Ponderado**: arestas com **peso ou custo**
- **Simples**: sem laços | **Completo**: todo vértice adjacente a todos

### Ramo 3 — Conectividade
- **Conexo**: existe caminho entre **todo par** de vértices
- **Desconexo**: pelo menos um par **sem caminho**
- **Fortemente conexo**: caminho de A→B e B→A (dígrafo)
- **Laço**: arco que parte e chega **no mesmo nó**

### Ramo 4 — Representações
- **Matriz de Adjacência**: `aij = 1` se vi adjacente a vj
- Grafo não-dirigido: matriz **simétrica**
- **Lista de Adjacência**: lista dos nós adjacentes a cada nó
- Grafo **esparso**: lista ocupa **menos espaço**

### Ramo 5 — Matriz vs Lista de Adjacência
- Matriz: **teste de vizinhança** imediato O(1)
- Lista: encontra adjacentes **facilmente**
- Lista gasta **menos espaço** em grafos esparsos
- Matriz gasta menos quando grafo é **denso**

---

## Dado crítico para o mapa
> A **soma dos graus** de todos os vértices de um grafo é sempre **par** (cada aresta contribui com 2 graus).
> Grafo **esparso**: poucos arcos; **denso**: muitos arcos em relação ao número de vértices.

---

## Questões de prova relevantes
- A soma dos graus de todos os vértices de um grafo é sempre par. → **Certo**
- Em grafos não direcionados, a matriz de adjacência é simétrica ao longo da diagonal principal. → **Certo**
- Um grafo é conexo quando existe pelo menos um caminho entre cada par de vértices. → **Certo**
