# Mapa 04 — QuickSort

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**QUICKSORT**

---

## Ramos e sub-pontos

### Ramo 1 — Definição e Estratégia
- Tipo **Divisão-e-Conquista**
- Divide em subgrupos via elemento **pivô**
- Esquerda: menores que pivô | Direita: maiores
- Ordena subgrupos **recursivamente**

### Ramo 2 — O Pivô
- Escolha do pivô é **crítica** para eficiência
- Geralmente: **primeiro elemento** da lista
- Melhor caso: pivô divide em **partes iguais**
- Pior caso: pivô é o **menor ou maior** valor

### Ramo 3 — Complexidade
- Melhor caso: `O(n log n)`
- Caso médio: `O(n log n)`
- Pior caso: `O(n²)` — pivô sempre extremo
- **Mais utilizado** na prática por ser mais rápido

### Ramo 4 — Características
- **Instável**: troca elementos distantes
- Pode ser **paralelizado** como o MergeSort
- Adaptável para **ordenação externa** (QuickSort Externo)
- Algoritmo **frágil**: baixa tolerância a erros de pivô

### Ramo 5 — Diferencial de Prova
- **Não usa** árvore de prioridades (heap) como estrutura
- Usa **lista ou vetor** como estrutura básica
- Divide em **2 subconjuntos** (não 4)
- Pivô **pode** ser um elemento repetido no vetor

---

## Dado crítico para o mapa
> QuickSort é **instável** e **não possui** complexidade linear. Seu pior caso é O(n²) quando o pivô é sempre o extremo.
> Pegadinha clássica: "QuickSort divide em 4 blocos" → **Errado**. Divide em 2 partes.

---

## Questões de prova relevantes
- A eficácia do QuickSort depende da escolha do pivô adequado ao conjunto de dados. → **Certo**
- O QuickSort é estável e executado em tempo linearmente dependente da quantidade de dados. → **Errado**
- O pivô do QuickSort não pode ser um elemento repetido no vetor. → **Errado**
