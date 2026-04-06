# Mapa 03 — Variáveis e Tipos de Dados

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**VARIÁVEIS**

---

## Ramos e sub-pontos

### Ramo 1 — Composição de uma variável
- **Identificador**: nome único da variável
- **Tipo de dado**: formato do valor armazenado
- **Valor**: conteúdo da variável (mutável)
- Declaração padrão: `[Tipo] identificador = valor`

### Ramo 2 — Tipos de dados primitivos
- `string`: conjunto de caracteres alfanuméricos; entre aspas
- `int`: números inteiros (4, 9, 293)
- `double` / `float`: números decimais com ponto (4.91, não 4,91)
- `boolean`: verdadeiro ou falso

### Ramo 3 — Variável vs Constante
- **Variável**: valor **pode** ser alterado durante execução
- **Constante**: valor **não pode** ser alterado após definição
- `5` ≠ `"5"` — número inteiro ≠ string de caractere

### Ramo 4 — Tipagem: Força
- **Fortemente tipada**: não permite operações entre tipos distintos → Python, Java
- **Fracamente tipada**: conversão implícita automática entre tipos → JavaScript, PHP

### Ramo 5 — Tipagem: Dinamicidade
- **Dinâmica**: tipo inferido pelo valor atribuído → JavaScript, Python
- **Estática**: declaração explícita do tipo obrigatória → Java, C++
- Força e dinamicidade são **independentes** entre si

---

## Dado crítico para o mapa
> **`5` ≠ `"5"`** — inteiro ≠ string; bancas cobram esse detalhe.
> Tipos de dados **sempre** devem ser definidos — mesmo em tipagem dinâmica (inferência).

---

## Questões de prova relevantes
- Os dados de um algoritmo devem ser definidos por tipos para operações corretas → **Certo**
- Tipagem dinâmica: tipo definido **sem indicação expressa** (inferido pelo valor) → **Certo**
- Tipagem estática: necessária **declaração explícita** do tipo junto à variável → **Certo**
