# Mapa 10 — Estruturas de Dados: Filas e Pilhas

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**FILAS & PILHAS**

---

## Ramos e sub-pontos

### Ramo 1 — Fila (Queue) — conceito
- Princípio **FIFO**: First In, First Out
- Primeiro a entrar = **primeiro a sair**
- Inserção sempre **no fim** da fila
- Remoção sempre **do início** da fila

### Ramo 2 — Operações da Fila
- **Enqueue** (enfileirar): insere elemento no fim
- **Dequeue** (desenfileirar): remove elemento do início
- **Front** (frente): consulta o elemento da frente sem remover
- Analogia: fila de banco — quem chegou primeiro sai primeiro

### Ramo 3 — Pilha (Stack) — conceito
- Princípio **LIFO**: Last In, First Out
- Último a entrar = **primeiro a sair**
- Inserção e remoção sempre **no topo**
- Analogia: tubo de Pringles — última batata = primeira a sair

### Ramo 4 — Operações da Pilha
- **Push** (empilhar): adiciona elemento **no topo**
- **Pop** (desempilhar): remove elemento **do topo**
- **Top** (topo): consulta elemento do topo sem remover
- Fundo da pilha = primeiro elemento inserido

### Ramo 5 — Diferenças e uso
- Fila: elemento mais antigo é removido primeiro
- Pilha: elemento mais recente é removido primeiro
- Ambas: estruturas homogêneas e unidimensionais
- Implementação: via extensões ou lista especializada

---

## Dado crítico para o mapa
> **FIFO = Fila** (First In, First Out)
> **LIFO = Pilha** (Last In, First Out)
> Bancas adoram trocar esses dois — memorize a sigla!

---

## Questões de prova relevantes
- Estrutura que usa LIFO → **Pilha** (Gabarito C)
- Remoção na fila remove elemento há **mais tempo** na estrutura → **Certo**
