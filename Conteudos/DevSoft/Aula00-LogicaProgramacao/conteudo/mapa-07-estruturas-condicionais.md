# Mapa 07 — Estruturas Condicionais

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**CONDICIONAIS**

---

## Ramos e sub-pontos

### Ramo 1 — Se...então (If-Then)
- Verifica se condição é **verdadeira**
- Se V → executa bloco Então
- Se F → **ignora** o bloco inteiro
- Estrutura de **seleção** (não de iteração!)

### Ramo 2 — Se...então...senão (If-Then-Else)
- Bloco **Então**: executado se condição V
- Bloco **Senão**: executado se condição F
- Garante **sempre** uma resposta ao programa
- Senão é o caminho "residual"

### Ramo 3 — Múltiplos senões (Else-If)
- Vários Senão em sequência
- Código varre do primeiro ao último Se
- Para na primeira condição verdadeira encontrada
- Muitos senões → pode prejudicar desempenho

### Ramo 4 — Escolha...caso (Switch-Case)
- Para **seleções múltiplas** de forma eficiente
- Cada **Caso** = uma condição diferente
- Último **Senão** = opção residual (se nenhum caso encaixar)
- Mais eficiente que múltiplos Se...Senão

### Ramo 5 — Condicionais aninhadas
- Condicional **dentro** de outra condicional
- Aumenta complexidade do código
- Pode prejudicar desempenho se excessivo
- Diagrama de bloco: losango com "Sim" e "Não" → IF-THEN-ELSE

---

## Dado crítico para o mapa
> **IF = estrutura de SELEÇÃO — não de iteração!**
> Bancas tentam confundir: "IF determina o caminho → é iteração?" → **Errado**, é seleção.

---

## Questões de prova relevantes
- Diagrama com "Sim/Não" → estrutura **IF-THEN-ELSE** (Gabarito C)
- A estrutura de controle IF pode ser classificada como **iteração** → **Errado** (é seleção)
