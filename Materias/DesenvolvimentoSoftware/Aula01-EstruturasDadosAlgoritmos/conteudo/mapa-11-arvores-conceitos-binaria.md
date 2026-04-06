# Mapa 11 — Árvores: Conceitos e Árvore Binária

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**ÁRVORES**

---

## Ramos e sub-pontos

### Ramo 1 — Conceitos Básicos
- Estrutura **hierárquica não-linear**
- Elemento **raiz**: único, nível 0
- **Folhas**: nós com grau 0 (sem filhos)
- **Grau**: quantidade de filhos de um nó

### Ramo 2 — Terminologia
- **Nível**: distância do nó até a raiz
- **Altura**: distância da raiz ao descendente mais afastado
- **Pai e filhos**: nó conectado a sub-árvores
- Toda folha tem **grau 0**

### Ramo 3 — Árvore Binária
- Todos os nós têm grau **0, 1 ou 2**
- Não armazena apenas **valores binários** — erro clássico!
- Máximo **2 filhos** por nó
- Sub-árvore **esquerda e direita**

### Ramo 4 — Tipos de Árvore Binária
- **Estritamente binária**: todos os nós têm grau **0 ou 2**
- **Completa**: todas as folhas no **mesmo nível**
- Completa com x folhas: sempre **(2x - 1) nós**
- Altura h, nível n: contém **(2^(h+1) - 1) nós**

### Ramo 5 — Representação
- Por **parênteses aninhados**: `(P (F1) (F2))`
- P é a raiz; F1 e F2 são filhos
- Estrutura **recursiva**: cada sub-árvore é uma árvore
- Árvore **representa organizações hierárquicas**

---

## Dado crítico para o mapa
> Árvore binária é aquela com grau máximo **2** por nó — não significa que armazena apenas 0 e 1.
> Árvore Binária Completa com x folhas tem **(2x - 1) nós** no total.

---

## Questões de prova relevantes
- Uma árvore binária é aquela que tem como conteúdo somente valores binários. → **Errado**
- O tipo de dados árvore representa organizações hierárquicas entre dados. → **Certo**
- Em uma árvore binária completa com 8 folhas, há 15 nós no total. → **Certo**
