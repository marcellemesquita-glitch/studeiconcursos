# Mapa 06 — Operadores Lógicos e Bitwise

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**LÓGICA BOOLEANA**

---

## Ramos e sub-pontos

### Ramo 1 — E lógico (AND / Conjunção)
- Verdadeiro **somente** se **ambos** forem verdadeiros
- V E V → **V**
- V E F → **F**
- F E V → **F**
- F E F → **F**

### Ramo 2 — OU lógico (OR / Disjunção)
- Verdadeiro se **ao menos um** for verdadeiro
- V OU V → **V**
- V OU F → **V**
- F OU V → **V**
- F OU F → **F**

### Ramo 3 — NÃO lógico (NOT / Negação)
- **Inverte** o valor booleano
- NÃO Verdadeiro → **Falso**
- NÃO Falso → **Verdadeiro**
- Age sobre **um único** valor (não compara dois)

### Ramo 4 — Precedência lógica
1. **NÃO** (maior precedência)
2. **E**
3. **OU** (menor precedência)
- Parênteses sempre têm precedência máxima

### Ramo 5 — Operadores Bitwise (bit a bit)
- AND `&`: ambos 1 → 1; senão → 0
- OR `|`: ao menos um 1 → 1
- XOR `^`: **somente um** 1 → 1; ambos iguais → 0
- NOT `~`: fórmula mágica → `~X = -(X + 1)` (ex: ~5 = -6)
- Right Shift `>>`: desloca bits à direita (divide por 2)
- Left Shift `<<`: desloca bits à esquerda (multiplica por 2)
- Zero-fill `>>>`: desloca à direita preenchendo com 0

---

## Dado crítico para o mapa
> Precedência: **NÃO → E → OU**
> Fórmula NOT bitwise: **~X = -(X + 1)**
> E lógico: exige **ambos** verdadeiros | OU lógico: basta **um** verdadeiro

---

## Questões de prova relevantes
- `4 & 1` = 0 | `7 | 2` = 7 | `~(-5)` = 4 | `9 >> 2` = 2 | `9 >>> 1` = 4 (Gabarito C)
- Tabela verdade do E: F E F = F; V E V = V → **sempre lembrar**
