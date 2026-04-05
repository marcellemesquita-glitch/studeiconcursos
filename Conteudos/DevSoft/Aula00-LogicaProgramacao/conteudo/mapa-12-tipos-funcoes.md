# Mapa 12 — Tipos de Funções

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**TIPOS DE FUNÇÕES**

---

## Ramos e sub-pontos

### Ramo 1 — Função Recursiva
- Chama **a si mesma** durante a execução
- Precisa de **caso base**: condição que para a recursão
- Precisa de **chamada recursiva**: reduz o problema a cada laço
- Sem caso base → loop infinito e quebra do código
- Ex clássico: fatorial(n) = n * fatorial(n-1); base: fatorial(0) = 1

### Ramo 2 — Função Pura
- Mesma entrada → **sempre mesma saída**
- **Sem efeitos colaterais** (não modifica variáveis globais, arquivos, BD)
- **Determinismo**: resultado depende apenas dos argumentos
- **Transparência referencial**: chamada pode ser substituída pelo resultado
- Base do paradigma funcional (Haskell, Scala)

### Ramo 3 — Função Nominada
- Tem **nome definido** na declaração
- Pode ser chamada de **qualquer parte** do código
- Permite reutilização ao longo do programa
- Funções pré-definidas: `print()`, `length()`, `Escrever()`

### Ramo 4 — Função Anônima (Lambda)
- **Sem nome** — contraponto da nominada
- Uso apenas **local** (não pode ser chamada externamente)
- Ex: funções lambda em Python
- Sintaxe: `int Quadrado = Função(x) retornar x * x`

### Ramo 5 — Função de Ordem Superior
- Recebe **outra função como argumento**
- E/ou **retorna uma função** como resultado
- Trata funções como "cidadãs de primeira classe"
- Ex: `aplicarOperacao(x, y, operacao)` → passa função `soma` ou `multiplicacao`

---

## Dado crítico para o mapa
> **Recursiva obriga CASO BASE** — sem ele = loop infinito
> **Função pura = mesma entrada → mesma saída SEMPRE**
> **Anônima = sem nome = uso local apenas**

---

## Questões de prova relevantes
- Função recursiva: faz **uma ou mais chamadas a ela mesma** dentro do bloco → **Certo**
- Função pura: propriedade principal = **ausência de efeitos colaterais** (Gabarito B)
- Código 01 (Python) com `return f(n-1) + f(n-2)` → **recursiva** | Código 02 com loop → **iterativa** (Gabarito A)
