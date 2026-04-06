# Mapa 06 — Complexidade de Algoritmos e Notação Big-O

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**COMPLEXIDADE BIG-O**

---

## Ramos e sub-pontos

### Ramo 1 — Definição
- Mede **custo computacional** de algoritmos
- Conta **operações** independente do hardware
- Representação do comportamento **assintótico**
- Depende apenas da **qualidade inerente** do algoritmo

### Ramo 2 — Hierarquia de Complexidades (crescente)
- `O(1)` Constante → `O(log n)` Logarítmica
- `O(n)` Linear → `O(n log n)` —
- `O(n²)` Quadrática → `O(n³)` Cúbica
- `O(c^n)` Exponencial → `O(n!)` Fatorial

### Ramo 3 — Notações Assintóticas
- `O` (Big-O): **pior caso** — mais usada em provas
- `Ω` (Big-Omega): **melhor caso**
- `Θ` (Big-Theta): **caso médio**
- Na prática: memorize o **pior caso** de cada método

### Ramo 4 — Base do Logaritmo
- **Irrelevante** na notação assintótica
- `O(log₂ n)` = `O(log₁₀ n)` = `O(ln n)`
- Base é uma **constante** — ignorada no Big-O
- Qualquer base pode ser usada sem erro

### Ramo 5 — Comparação de Eficiência
- Algoritmo `O(n)` é **melhor** que `O(n²)`
- `O(1)` é **o mais eficiente** possível
- `O(n log n)` é melhor que `O(n²)` para n grande
- Constantes e coeficientes são **ignorados** no Big-O

---

## Dado crítico para o mapa
> A base do logaritmo **não importa** em notação assintótica. O(log₂ n) = O(log n).
> Ordem crescente de eficiência: O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2^n) < O(n!)

---

## Questões de prova relevantes
- Algoritmos com complexidade O(n log n) possuem complexidade assintótica menor que O(n²). → **Certo**
- A base do logaritmo utilizada na notação Big-O influencia na comparação de complexidade de algoritmos. → **Errado**
- O(log₂ n) e O(log₁₀ n) representam classes de complexidade diferentes. → **Errado**
