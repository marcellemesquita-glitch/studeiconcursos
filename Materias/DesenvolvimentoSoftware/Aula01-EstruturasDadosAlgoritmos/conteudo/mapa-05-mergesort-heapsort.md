# Mapa 05 — MergeSort e HeapSort

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**MERGE E HEAP**

---

## Ramos e sub-pontos

### Ramo 1 — MergeSort (Intercalação)
- Tipo **Divisão-e-Conquista**
- Divide lista em **duas metades** recursivamente
- **Intercala** as metades ordenadas
- Pode ser **paralelizado** como o QuickSort

### Ramo 2 — MergeSort: Complexidade
- Melhor caso: `O(n log n)`
- Caso médio: `O(n log n)`
- Pior caso: `O(n log n)`
- **Sempre O(n log n)** — mais previsível que Quick

### Ramo 3 — MergeSort: Características
- **Estável**: preserva ordem de chaves iguais
- Melhor opção quando **pior caso importa**
- Usado em **ordenação externa** (dados em disco)
- Problema decomponível em instâncias menores

### Ramo 4 — HeapSort (Seleção)
- Usa estrutura de dados **heap**
- Insere elementos no heap; remove da **raiz** em ordem
- Heap: representado como **árvore ou vetor**
- Armazenamento auxiliar fora do array é **constante**

### Ramo 5 — HeapSort: Complexidade e Características
- Melhor caso: `O(n log n)`
- Caso médio: `O(n log n)`
- Pior caso: `O(n log n)`
- **Instável** | Melhor pior caso entre os métodos

---

## Dado crítico para o mapa
> **MergeSort e HeapSort** têm O(n log n) em **todos os casos** — os mais previsíveis.
> HeapSort usa **heap** (não árvore de busca binária) e seu espaço auxiliar é **constante** durante a execução.

---

## Questões de prova relevantes
- O MergeSort é baseado na estratégia de divisão-e-conquista e é um algoritmo estável. → **Certo**
- O HeapSort é um algoritmo em que a quantidade de elementos armazenada fora do arranjo de entrada é constante durante toda a execução. → **Certo**
- Entre HeapSort, QuickSort e BubbleSort, o QuickSort é o mais eficiente no pior caso. → **Errado**
