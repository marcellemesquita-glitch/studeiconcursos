# Spec — Resumo Esquematizado via Canva MCP

**Data:** 2026-04-05
**Escopo do teste:** 1 arquivo `.md` → 1 página PDF (Informática / Métodos de Ordenação)

---

## Objetivo

Criar um agente que lê um arquivo `.md` de conteúdo estruturado (gerado por outra skill) e produz automaticamente uma página de resumo esquematizado no Canva, exportando como PDF.

---

## Formato do arquivo de entrada

Cada `.md` segue esta estrutura:

```
# Título do Tópico
> Matéria: X | Aula Y
> Cor: #hex + #hex

## Tema central
**NOME DO TEMA**

## Ramos e sub-pontos
### Ramo 1 — Nome
- bullet
- bullet

## Dado crítico para o mapa
> texto do destaque

## Questões de prova relevantes
- enunciado → **Certo/Errado**
```

---

## Design da página gerada

### Anatomia (A4 vertical)

```
┌─────────────────────────────────────────┐
│  [ÍCONE]  TÍTULO DO TÓPICO              │  ← cabeçalho cor da matéria
├─────────────────────────────────────────┤
│                                         │
│  ┌── CATEGORIA 1 ──┐                   │  ← cápsula colorida
│  • ponto A                              │
│  • ponto B                              │
│                                         │
│  ┌── CATEGORIA 2 ──┐                   │
│  • ponto A                              │
│  • ponto B                              │
│                                         │
│  ┌─────────────────────────────────┐   │
│  │  ⚠ DADO CRÍTICO / CAI NA PROVA │   │  ← caixa de destaque
│  │  texto do dado crítico          │   │
│  └─────────────────────────────────┘   │
│                                         │
│  [ícone decorativo]            pág. X  │  ← rodapé
└─────────────────────────────────────────┘
```

### Identidade visual — Informática (teste)

| Elemento | Valor |
|---|---|
| Cor principal | Cinza escuro `#2C3E50` |
| Cor destaque | Ciano `#00BCD4` |
| Ícone | Monitor / chip |
| Fonte títulos | Semi-handwritten ou bold sans-serif |
| Fonte corpo | Sans-serif limpa |

---

## Fluxo de produção

```
1. Agente lê o arquivo .md
2. Extrai: título, matéria, cores, ramos (categorias + bullets), dado crítico
3. [Primeira vez por matéria] Canva MCP cria template base com identidade visual
4. Canva MCP preenche o conteúdo no template (generate-design-structured)
5. Usuário revisa o design diretamente no Canva e aprova ou solicita ajuste
```

---

## Ferramentas Canva MCP utilizadas

- `generate-design-structured` — cria o design com estrutura e conteúdo controlados
- `get-design-pages` — verifica o resultado gerado

---

## Escopo do teste (MVP)

- **Entrada:** `Materias/DesenvolvimentoSoftware/Aula01-EstruturasDadosAlgoritmos/conteudo/mapa-01-metodos-ordenacao-conceitos.md`
- **Saída:** 1 design criado no Canva, disponível para revisão direta na plataforma
- **Critério de sucesso:** página visualmente coerente com o estilo de referência, conteúdo correto, pronta para revisão humana

---

## Fora do escopo (por enquanto)

- Exportação como PDF
- Outros arquivos `.md`
- Outras matérias
- Índice / capa
- Questões de prova como seção separada
