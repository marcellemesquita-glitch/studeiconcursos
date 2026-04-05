# Mapa 05 — Operadores Matemáticos e Relacionais

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**OPERADORES**

---

## Ramos e sub-pontos

### Ramo 1 — Operadores matemáticos básicos
- `+` adição | `-` subtração
- `*` multiplicação
- `/` divisão real (resultado decimal)
- `\` divisão inteira (descarta decimal)

### Ramo 2 — Operadores matemáticos especiais
- `^` exponenciação (3^2 = 9)
- `%` módulo: **resto** da divisão (5%2 = 1)
- `++` incremento: soma 1 à variável
- `--` decremento: subtrai 1 da variável
- `+` em strings = **concatenação** ("Felipe" + "Mathias" = "FelipeMathias")

### Ramo 3 — Precedência matemática
1. Parênteses `()`
2. Incremento/decremento `++` `--`
3. Multiplicação, divisão e módulo `*` `/` `%`
4. Adição e subtração `+` `-`

### Ramo 4 — Operadores relacionais
- `==` igualdade (comparação, não atribuição!)
- `!=` ou `<>` diferença
- `>` maior que | `<` menor que
- `>=` maior ou igual | `<=` menor ou igual
- Retorno: **sempre booleano** (verdadeiro ou falso)

### Ramo 5 — Comparação de strings (lexicográfica)
- Letras comparadas pelo código ASCII
- Minúsculas > maiúsculas (`a` > `A`)
- Comparação caractere a caractere
- Ex: "Mario" > "Maria" (último caractere: `o` > `a`)

---

## Dado crítico para o mapa
> **`=` é atribuição | `==` é comparação**
> Módulo `%` = resto da divisão: `5 % 2 = 1`
> Decimais com **ponto**, não vírgula: `1.99`, não `1,99`

---

## Questões de prova relevantes
- `calc = 5 % 2; imprime(calc)` → resultado = **1** (Gabarito A)
- `X = 4 * 3 + 2 % 2` → `X = 12 + 0 = 12` (multiplicação e módulo primeiro)
