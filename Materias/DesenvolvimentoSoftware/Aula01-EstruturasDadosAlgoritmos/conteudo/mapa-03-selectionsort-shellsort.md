# Mapa 03 — SelectionSort e ShellSort

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**SELECTION E SHELL**

---

## Ramos e sub-pontos

### Ramo 1 — SelectionSort (Seleção)
- Seleciona o **menor elemento** da parte direita
- Troca com o **primeiro elemento** da parte direita
- Realiza **poucas operações de swap**
- Superior ao Bubble, inferior ao Insertion

### Ramo 2 — SelectionSort: Complexidade
- Melhor caso: `O(n²)`
- Caso médio: `O(n²)`
- Pior caso: `O(n²)`
- **Sempre O(n²)** — não melhora com listas ordenadas

### Ramo 3 — SelectionSort: Características
- **Instável**: troca elementos distantes
- Ponto forte: **poucas trocas** (swap)
- Considera lista dividida: **esquerda ordenada**
- Parte esquerda sempre **menor ou igual** à direita

### Ramo 4 — ShellSort (Inserção)
- Extensão do **InsertionSort**
- Compara elementos com **distância gap**
- Aplica InsertionSort em **vários segmentos**
- Mais eficiente dentre os de **ordem quadrática**

### Ramo 5 — ShellSort: Complexidade
- Melhor caso: `O(n log n)`
- Caso médio: **Depende do gap**
- Pior caso: `O(n²)`
- **Instável**: pode trocar elementos não adjacentes

---

## Dado crítico para o mapa
> SelectionSort tem complexidade **sempre O(n²)** nos três casos — diferente de Bubble e Insertion que têm melhor caso O(n).
> ShellSort é o **mais eficiente dentre os de ordem quadrática** (pior caso), mas o caso médio depende da sequência de gaps utilizada.

---

## Questões de prova relevantes
- O SelectionSort pode funcionar em tempo O(n) para alguns conjuntos de entrada. → **Errado**
- O ShellSort é uma extensão do InsertionSort que utiliza o conceito de distância (gap) entre elementos. → **Certo**
- O SelectionSort é classificado como método de ordenação por seleção e é instável. → **Certo**
