# Mapa 07 — Pesquisa de Dados: Busca Sequencial e Binária

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**BUSCA DE DADOS**

---

## Ramos e sub-pontos

### Ramo 1 — Busca Sequencial
- Inspeciona posições **uma por uma**
- Funciona em listas **ordenadas ou não**
- Complexidade: `O(n)` — busca **linear**
- Aceitável para listas **pequenas ou dinâmicas**

### Ramo 2 — Busca Sequencial: Casos
- Melhor caso: X na **1ª posição** → 1 comparação
- Pior caso: X na **última posição** → N comparações
- Caso médio: encontrado após **(n+1)/2** comparações
- **Inaceitável** para vetores de médio/grande porte

### Ramo 3 — Busca Binária
- Requer vetor **ordenado** — pré-condição obrigatória
- Divide espaço de busca ao meio repetidamente
- Estratégia **divisão-e-conquista**
- Complexidade: `O(log₂ n)`

### Ramo 4 — Busca Binária: Funcionamento
- Compara X com **elemento central**
- Se X < central: busca na **metade esquerda**
- Se X > central: busca na **metade direita**
- Repete até encontrar ou intervalo **vazio**

### Ramo 5 — Comparação entre Buscas
- Binária **não é sempre** mais rápida que sequencial
- Melhor caso da sequencial bate o pior da binária
- Para 2048 elementos: binária faz **11 comparações** (2¹¹=2048)
- Sequencial: até **2048 comparações** no pior caso

---

## Dado crítico para o mapa
> Busca Binária requer vetor **ordenado**. A complexidade é O(log₂ n) — para 2048 elementos, no máximo **11** comparações.
> A busca binária **não é sempre** mais rápida: no melhor caso da sequencial (elemento na 1ª posição), ela é mais rápida.

---

## Questões de prova relevantes
- O método de busca binária requer, no máximo, log₂(n) comparações para localizar o elemento pesquisado. → **Certo**
- O método de busca binária sempre efetuará menos comparações que o método de busca sequencial. → **Errado**
- Para pesquisar em um array de 2048 elementos pelo método de busca binária, no pior caso, são necessárias 11 comparações. → **Certo**
