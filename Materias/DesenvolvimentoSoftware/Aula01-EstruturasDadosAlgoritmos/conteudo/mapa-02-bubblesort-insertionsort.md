# Mapa 02 — BubbleSort e InsertionSort

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**BUBBLE E INSERTION**

---

## Ramos e sub-pontos

### Ramo 1 — BubbleSort (Troca)
- Compara **pares adjacentes** e troca
- Elemento "sobe" posição por posição
- Após n-1 iterações: **lista ordenada**
- Estável: preserva ordem de iguais

### Ramo 2 — BubbleSort: Complexidade
- Melhor caso: `O(n)` (lista já ordenada)
- Caso médio: `O(n²)`
- Pior caso: `O(n²)`
- Simples mas **ineficiente** para listas grandes

### Ramo 3 — InsertionSort (Inserção)
- Divide lista em **parte esquerda** (ordenada) e direita
- Insere cada elemento na **posição correta**
- Eficiente para listas **já quase ordenadas**
- Também chamado de **Inserção Direta**

### Ramo 4 — InsertionSort: Complexidade
- Melhor caso: `O(n)` (lista já ordenada)
- Caso médio: `O(n²)`
- Pior caso: `O(n²)`
- Melhor desempenho absoluto que BubbleSort

### Ramo 5 — Comparação
- Ambos são **estáveis**
- Ambos têm pior caso `O(n²)`
- InsertionSort **mais eficiente** que BubbleSort
- Ambos eficazes em **listas pequenas**

---

## Dado crítico para o mapa
> InsertionSort é significativamente **mais rápido** que BubbleSort em termos absolutos, especialmente em listas parcialmente ordenadas.
> BubbleSort tem melhor caso O(n) — isso ocorre apenas quando a lista JÁ está ordenada.

---

## Questões de prova relevantes
- O InsertionSort é classificado como método de ordenação por inserção. → **Certo**
- O BubbleSort e o InsertionSort possuem a mesma complexidade no pior caso: O(n²). → **Certo**
- O InsertionSort é instável, pois troca elementos de chaves iguais. → **Errado**
