# Resumo Esquematizado via Canva MCP — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ler um arquivo `.md` de conteúdo estruturado e gerar automaticamente um resumo esquematizado no Canva (infográfico A4), pronto para revisão humana.

**Architecture:** O agente lê e parseia o markdown, constrói uma query detalhada descrevendo o layout e conteúdo, chama `generate-design` do Canva MCP com `design_type: infographic`, e o usuário seleciona o candidato preferido via `create-design-from-candidate`.

**Tech Stack:** Canva MCP (`generate-design`, `create-design-from-candidate`, `get-design-content`)

---

## Arquivo de entrada (teste)

```
Materias/DesenvolvimentoSoftware/Aula01-EstruturasDadosAlgoritmos/conteudo/mapa-01-metodos-ordenacao-conceitos.md
```

---

## Task 1: Ler e parsear o markdown

**Files:**
- Read: `Materias/DesenvolvimentoSoftware/Aula01-EstruturasDadosAlgoritmos/conteudo/mapa-01-metodos-ordenacao-conceitos.md`

- [ ] **Step 1: Ler o arquivo**

Use a ferramenta Read para ler o arquivo. O arquivo tem a seguinte estrutura:

```
# Título
> Matéria: X | Aula Y
> Cor: #hex + #hex

## Tema central
**NOME**

## Ramos e sub-pontos
### Ramo N — Nome
- bullet

## Dado crítico para o mapa
> texto

## Questões de prova relevantes
- enunciado → **Certo/Errado**
```

- [ ] **Step 2: Extrair os campos necessários**

Do arquivo lido, extraia e anote:

| Campo | Valor esperado |
|---|---|
| Título | Métodos de Ordenação: Conceitos Básicos |
| Matéria | Informática |
| Cor primária | `#2C3E50` (cinza escuro — identidade Informática) |
| Cor destaque | `#00BCD4` (ciano — identidade Informática) |
| Tema central | MÉTODOS DE ORDENAÇÃO |
| Ramo 1 | Definição — 4 bullets |
| Ramo 2 | Estabilidade — 4 bullets |
| Ramo 3 | Classificação por Método — 4 bullets |
| Ramo 4 | Casos de Complexidade — 4 bullets |
| Ramo 5 | Contexto de Prova — 4 bullets |
| Dado crítico | "Métodos Estáveis: Bubble, Insertion e Merge. Os demais são instáveis." |

> Nota: As cores `#2C3E50` e `#00BCD4` são a identidade visual definida para a matéria Informática, independente do que estiver no arquivo .md. O arquivo pode sugerir outras cores — ignore e use as da identidade da matéria.

---

## Task 2: Construir a query e gerar o design no Canva

**Tools:** `mcp__claude_ai_Canva__generate-design`

- [ ] **Step 1: Montar a query**

A query deve ser detalhada. Use exatamente este formato, substituindo os valores extraídos na Task 1:

```
Create a one-page structured study summary (resumo esquematizado) for Brazilian public exam (concurso) preparation.

Subject: Informática
Topic: MÉTODOS DE ORDENAÇÃO
Style: Clean, colorful, educational infographic. Inspired by Brazilian handwritten-style study summaries (like "resumos esquematizados"). Handwritten or semi-handwritten font for titles, clean sans-serif for body text. White background.
Color scheme: Primary dark gray #2C3E50, accent cyan #00BCD4.

Layout (top to bottom):
1. Header bar in #2C3E50: icon of a computer monitor on the left, title "MÉTODOS DE ORDENAÇÃO" in bold white text, subtitle "Informática" below.

2. Five content sections, each with:
   - A rounded pill/capsule label in #00BCD4 with white text (the category name)
   - Bullet points below the capsule

Section 1 — DEFINIÇÃO:
• Posicionam elementos em ordem definida
• Objetivo: acesso rápido e eficiente
• Aplicados sobre estruturas de dados
• Algoritmos: Bubble, Quick, Merge...

Section 2 — ESTABILIDADE:
• Estável: preserva ordem de chaves iguais
• Estáveis: BubbleSort, InsertionSort, MergeSort
• Instáveis: SelectionSort, QuickSort, HeapSort, ShellSort
• Chaves idênticas mantêm posição relativa

Section 3 — CLASSIFICAÇÃO POR MÉTODO:
• Troca: BubbleSort, QuickSort
• Inserção: InsertionSort, ShellSort
• Seleção: SelectionSort, HeapSort
• Intercalação: MergeSort

Section 4 — CASOS DE COMPLEXIDADE:
• Melhor caso: entrada já ordenada
• Pior caso: entrada na ordem inversa
• Caso médio: ordem aleatória
• Notação: O(n), O(n²), O(n log n)

Section 5 — CONTEXTO DE PROVA:
• Banca cobra qual método é estável
• Cobra classificação (troca/inserção/seleção)
• Busca Sequencial NÃO é método de ordenação
• Diferença entre ordenação e pesquisa

3. Highlighted alert box at the bottom in a warm salmon/orange color:
   "⚠ DADO CRÍTICO: Métodos Estáveis: Bubble, Insertion e Merge. Os demais (Selection, Quick, Heap, Shell) são instáveis. Cuidado: banca frequentemente troca 'ordenação' com 'pesquisa'."

4. Footer: small page number "01" on the right, small "Informática" label on the left.
```

- [ ] **Step 2: Chamar generate-design**

Chame `mcp__claude_ai_Canva__generate-design` com:
```json
{
  "design_type": "infographic",
  "query": "<query montada no step anterior>",
  "user_intent": "Criar resumo esquematizado de Métodos de Ordenação para concurso BB"
}
```

A ferramenta retornará uma lista de candidatos de design.

- [ ] **Step 3: Apresentar candidatos ao usuário**

Mostre os candidatos gerados e peça ao usuário para escolher o preferido (ex: "Qual candidato você prefere? 1, 2 ou 3?").

---

## Task 3: Adicionar o design escolhido à conta do Canva

**Tools:** `mcp__claude_ai_Canva__create-design-from-candidate`

- [ ] **Step 1: Chamar create-design-from-candidate**

Com o ID do candidato escolhido pelo usuário, chame `mcp__claude_ai_Canva__create-design-from-candidate`:
```json
{
  "candidate_id": "<id do candidato escolhido>",
  "user_intent": "Salvar resumo esquematizado de Métodos de Ordenação na conta"
}
```

A ferramenta retorna o `design_id` do design criado na conta.

- [ ] **Step 2: Registrar o design_id**

Anote o `design_id` retornado. Ele será usado para verificação e futuras edições.

---

## Task 4: Verificar o conteúdo gerado

**Tools:** `mcp__claude_ai_Canva__get-design-content`

- [ ] **Step 1: Chamar get-design-content**

```json
{
  "design_id": "<design_id da Task 3>",
  "content_types": ["richtexts"],
  "user_intent": "Verificar conteúdo do resumo gerado"
}
```

- [ ] **Step 2: Comparar com o markdown original**

Verifique se os seguintes elementos estão presentes no conteúdo retornado:
- [ ] Título "MÉTODOS DE ORDENAÇÃO"
- [ ] 5 categorias: DEFINIÇÃO, ESTABILIDADE, CLASSIFICAÇÃO POR MÉTODO, CASOS DE COMPLEXIDADE, CONTEXTO DE PROVA
- [ ] Dado crítico sobre métodos estáveis (Bubble, Insertion, Merge)

- [ ] **Step 3: Reportar ao usuário**

Informe ao usuário:
- Link ou design_id para acessar o design no Canva
- Quais elementos foram confirmados no conteúdo
- Se houver discrepâncias, liste-as para o usuário revisar manualmente no Canva

---

## Critério de sucesso

- Design criado na conta Canva do usuário
- Conteúdo dos 5 ramos e dado crítico presentes
- Identidade visual Informática aplicada (cinza escuro + ciano)
- Usuário consegue abrir e revisar o design diretamente no Canva

---

## Fora do escopo deste plano

- Exportação como PDF
- Outras matérias ou arquivos .md
- Índice / capa
- Questões de prova como seção separada
- Edição programática do design após geração
