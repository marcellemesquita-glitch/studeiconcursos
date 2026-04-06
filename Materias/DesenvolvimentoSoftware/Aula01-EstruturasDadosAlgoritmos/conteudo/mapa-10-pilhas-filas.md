# Mapa 10 — Pilhas e Filas

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**PILHAS E FILAS**

---

## Ramos e sub-pontos

### Ramo 1 — Pilha: Definição
- Conjunto ordenado com inserção/remoção no **topo**
- Política **LIFO** — Last In First Out
- Analogia: pilha de pratos — **último entra, primeiro sai**
- Subespécie de **lista** com restrições de acesso

### Ramo 2 — Pilha: Operações
- `push`: **insere** elemento no topo
- `pop`: **remove** elemento do topo
- `top` (check): **consulta** elemento do topo
- Implementada por **vetores** ou **listas encadeadas**

### Ramo 3 — Fila: Definição
- Conjunto ordenado com inserção no **fim** e remoção no **início**
- Política **FIFO** — First In First Out
- Analogia: fila de banco — **primeiro a entrar, primeiro a sair**
- Possui **cabeça** (início) e **cauda** (fim)

### Ramo 4 — Fila: Operações e Variações
- `Enqueue`: **insere** no final da fila
- `Dequeue`: **remove** do início da fila
- **Deque** (Double Ended Queue): insere/remove em **ambas** as extremidades
- Deque usado em **sistemas distribuídos**

### Ramo 5 — Comparação e Implementação
- Pilha: **LIFO** | Fila: **FIFO** — nunca confundir
- Ambas podem ser em **vetores ou listas encadeadas**
- Pilha **não** é exclusiva de listas encadeadas
- Fila: item inserido no **fim**, removido no **início**

---

## Dado crítico para o mapa
> Pilha = **LIFO** (último a entrar, primeiro a sair). Fila = **FIFO** (primeiro a entrar, primeiro a sair).
> Pegadinha: banca diz "Pilhas são FIFO" → **Errado**. Pilhas são LIFO.

---

## Questões de prova relevantes
- A fila é uma lista de elementos em que os itens são sempre inseridos em uma extremidade e excluídos da outra. → **Certo**
- Pilhas são estruturas de dados do tipo FIFO, em que o primeiro elemento inserido será o primeiro a ser retirado. → **Errado**
- Pilhas só podem ser implementadas em listas encadeadas. → **Errado**
