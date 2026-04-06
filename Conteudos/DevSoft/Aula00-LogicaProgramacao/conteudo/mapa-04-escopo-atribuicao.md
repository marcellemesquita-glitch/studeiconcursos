# Mapa 04 — Escopo e Atribuição

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**ESCOPO & ATRIBUIÇÃO**

---

## Ramos e sub-pontos

### Ramo 1 — Escopo global
- Variável acessível em **qualquer ponto** do código
- Dentro ou fora de funções, métodos e classes
- Declarada fora de qualquer bloco de código

### Ramo 2 — Escopo local
- Acessível **somente no contexto** em que foi criada
- Ex: variável criada dentro de classe → só existe ali
- Ao sair do bloco, a variável deixa de existir

### Ramo 3 — Atribuição por valor
- Cópia do **valor** é feita para a nova variável
- Modificar a original **não** afeta a cópia
- Modificar a cópia **não** afeta a original
- Tipos primitivos (int, string) geralmente usam este método

### Ramo 4 — Atribuição por referência
- Cópia do **endereço de memória** é feita
- Ambas as variáveis apontam para o **mesmo local**
- Modificar uma **afeta** a outra
- Exige menos memória (sem duplicação do dado)

### Ramo 5 — Ordem de leitura e boas práticas
- **Estrutura sequencial**: código lido de cima para baixo
- **Hoisting**: JavaScript move variáveis para o topo (exceção)
- **Indentação**: hierarquia visual; obrigatória em Python
- **Ponto e vírgula** `;`: delimita fim de instrução (opcional em algumas linguagens)

---

## Dado crítico para o mapa
> **Por valor → cópia independente** (não se afetam)
> **Por referência → mesmo endereço** (mudança em uma afeta a outra)

---

## Questões de prova relevantes
- Passagem por valor: copia o valor; alterações na função **não afetam** variável real → **Certo**
- Indentação é essencial para hierarquia; obrigatória em Python → **Certo**
- Hoisting (JavaScript): variável pode ser usada antes de ser declarada → **Certo**
