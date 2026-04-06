# Mapa 09 — Vetores, Matrizes e Lista Encadeada

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**VETORES E LISTAS**

---

## Ramos e sub-pontos

### Ramo 1 — Vetor (Array)
- Estrutura **linear homogênea**
- Acesso por **um índice** — acesso direto `O(1)`
- Posições **contíguas** de memória
- Pode ser **estático ou dinâmico**

### Ramo 2 — Matriz
- Arranjo **bidimensional/multidimensional**
- Dois índices: **linha e coluna**
- Alocação **estática e sequencial**
- Elementos do **mesmo tipo** — homogênea

### Ramo 3 — Lista Encadeada (Linked List)
- Estrutura **dinâmica** de nós encadeados
- Cada nó: **campo info** + **campo endereço** (ponteiro)
- Último nó aponta para **NULL**
- Acesso **sequencial** O(n) — não tem acesso direto

### Ramo 4 — Tipos de Listas Encadeadas
- **Linear**: nó final aponta para NULL
- **Circular**: nó final aponta para o **primeiro**
- **Duplamente encadeada**: dois ponteiros (anterior + próximo)
- Circular dupla: percorrida em **qualquer sentido**

### Ramo 5 — Operações e Fragmentação
- 5 operações: Criação, Busca, Inclusão, Remoção, Destruição
- Lista elimina **fragmentação externa** de memória
- Vetor: acesso direto | Lista: **acesso sequencial**
- Lista: **dinâmica** — tamanho muda durante execução

---

## Dado crítico para o mapa
> Vetor: acesso `O(1)` (direto). Lista encadeada: acesso `O(n)` (sequencial).
> Lista duplamente encadeada: cada elemento referencia **anterior e próximo** — permite percorrer em qualquer sentido.

---

## Questões de prova relevantes
- Listas encadeadas são estruturas de dados dinâmicas; o número de nós pode ser alterado durante execução. → **Certo**
- A lista encadeada linear permite percorrer em qualquer sentido, pois cada nó armazena dois ponteiros. → **Errado**
- Filas podem ser implementadas tanto em listas encadeadas quanto em vetores. → **Certo**
