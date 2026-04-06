# Mapa 01 — Métodos de Ordenação: Conceitos Básicos

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**MÉTODOS DE ORDENAÇÃO**

---

## Ramos e sub-pontos

### Ramo 1 — Definição
- **Posicionam** elementos em ordem definida
- Objetivo: **acesso rápido** e eficiente
- Aplicados sobre **estruturas de dados**
- Algoritmos: Bubble, Quick, Merge...

### Ramo 2 — Estabilidade
- **Estável**: preserva ordem de chaves iguais
- Estáveis: `BubbleSort`, `InsertionSort`, `MergeSort`
- **Instáveis**: `SelectionSort`, `QuickSort`, `HeapSort`, `ShellSort`
- Chaves idênticas mantêm **posição relativa**

### Ramo 3 — Classificação por Método
- **Troca**: BubbleSort, QuickSort
- **Inserção**: InsertionSort, ShellSort
- **Seleção**: SelectionSort, HeapSort
- **Intercalação**: MergeSort

### Ramo 4 — Casos de Complexidade
- **Melhor caso**: entrada já ordenada
- **Pior caso**: entrada na ordem inversa
- **Caso médio**: ordem aleatória
- Notação: `O(n)`, `O(n²)`, `O(n log n)`

### Ramo 5 — Contexto de Prova
- Banca cobra **qual método é estável**
- Cobra **classificação** (troca/inserção/seleção)
- Busca Sequencial **não é** método de ordenação
- Diferença entre ordenação e **pesquisa**

---

## Dado crítico para o mapa
> Métodos Estáveis: **Bubble, Insertion e Merge**. Os demais (Selection, Quick, Heap, Shell) são instáveis.
> Cuidado: banca frequentemente troca "ordenação" com "pesquisa" — Busca Sequencial é pesquisa, não ordenação.

---

## Questões de prova relevantes
- São exemplos de algoritmos de ordenação: BubbleSort, QuickSort e InsertionSort. → **Certo**
- A Busca Sequencial é um algoritmo de ordenação de dados. → **Errado**
- O método BubbleSort é classificado como ordenação por troca. → **Certo**
