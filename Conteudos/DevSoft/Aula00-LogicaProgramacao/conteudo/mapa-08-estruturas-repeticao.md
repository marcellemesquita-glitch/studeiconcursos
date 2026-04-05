# Mapa 08 — Estruturas de Repetição

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**REPETIÇÃO / LOOPS**

---

## Ramos e sub-pontos

### Ramo 1 — Enquanto (While)
- Verifica condição **ANTES** de executar
- Para quando condição se torna **FALSA**
- Pode executar **0 vezes** (se condição já for F)
- Sintaxe: `Enquanto (condição) Faça: ... Fim Enquanto`

### Ramo 2 — Repita...até (Repeat-Until)
- Verifica condição **DEPOIS** de executar
- Para quando condição se torna **VERDADEIRA**
- Executa o bloco ao menos **1 vez** (sempre)
- Sintaxe: `Repita: ... Até (condição) Fim Repita`

### Ramo 3 — Faça...enquanto (Do-While)
- Verifica condição **DEPOIS** de executar
- Para quando condição se torna **FALSA**
- Executa o bloco ao menos **1 vez** (sempre)
- Diferença do Repita...até: para quando **F** (não V)

### Ramo 4 — Para (For)
- Número **fixo** de iterações definido no início
- Três partes: `(início; condição de parada; incremento)`
- Variável local de controle do laço
- Alternativa: `Para i de x até z Faça`

### Ramo 5 — Estrutura de Desvio (GoTo)
- **Desvio incondicional**: pula linhas sem condição
- Representado por `Vá para` no pseudocódigo
- Não suportado nativamente em muitas linguagens
- Uso: pular blocos inteiros em situações específicas

---

## Dado crítico para o mapa
> **Repita...até** → para quando condição = **VERDADEIRA**
> **Faça...enquanto** → para quando condição = **FALSA**
> **Enquanto** → pode executar **0 vezes** | **Repita/Faça** → executa ao menos **1 vez**

---

## Comparativo rápido

| Estrutura | Verifica | Para quando | Mínimo de execuções |
|-----------|----------|-------------|---------------------|
| Enquanto | Antes | FALSA | 0 |
| Repita...até | Depois | VERDADEIRA | 1 |
| Faça...enquanto | Depois | FALSA | 1 |
| Para | Antes | FALSA (fixo) | 0 |

---

## Questões de prova relevantes
- Fluxo: bloco → verifica → repete se F → é **Repita...até** (Gabarito C)
- `constante A = 50; enquanto (A > 0) A -= 5;` → A é constante, valor não muda → imprime **50** (Gabarito: Errado)
