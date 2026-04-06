# Mapa 12 — Árvore de Busca Binária, AVL e Percursos

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**BUSCA BINÁRIA E AVL**

---

## Ramos e sub-pontos

### Ramo 1 — Árvore de Busca Binária (ABB)
- Sub-árvore **esquerda**: chaves **menores** que o nó
- Sub-árvore **direita**: chaves **maiores** que o nó
- Busca em `O(log n)` médio, `O(n)` pior caso
- Pior caso: árvore **degenerada** (lista encadeada)

### Ramo 2 — Percursos na Árvore
- **Pré-Ordem**: Raiz → Esquerda → Direita
- **In-Ordem**: Esquerda → Raiz → Direita (crescente!)
- **Pós-Ordem**: Esquerda → Direita → Raiz
- In-Ordem em ABB = resultado em **ordem crescente**

### Ramo 3 — Árvore AVL
- ABB **autobalanceável** (Adelson-Vesky e Landis)
- Diferença de altura entre sub-árvores: **máx. 1**
- Rebalanceia por **rotações** quando violada
- Garante `O(log n)` em **todos** os casos

### Ramo 4 — Rotações AVL
- Caso **Esquerda-Esquerda**: rotação simples à **direita**
- Caso **Direita-Direita**: rotação simples à **esquerda**
- Caso **Esquerda-Direita**: rotação dupla (esquerda + direita)
- Caso **Direita-Esquerda**: rotação dupla (direita + esquerda)

### Ramo 5 — Árvores B e B+
- Árvore B: base da maioria dos **bancos de dados modernos**
- Dados armazenados em **nós internos e folhas**
- Árvore B+: dados **somente nas folhas**
- Chaves: em qualquer nó em B, qualquer nó em B+

---

## Dado crítico para o mapa
> In-Ordem em ABB sempre retorna elementos em **ordem crescente**.
> AVL mantém diferença de altura ≤ 1 entre sub-árvores — usa rotações para rebalancear.

---

## Questões de prova relevantes
- Em uma árvore AVL, para qualquer nó, a diferença de altura entre as sub-árvores esquerda e direita não pode ser maior que 1. → **Certo**
- O percurso em in-ordem de uma árvore binária de busca produz os valores em ordem crescente. → **Certo**
- Na Árvore B+, os dados podem ser armazenados tanto nos nós internos quanto nas folhas. → **Errado**
