# Mapa 09 — Estruturas de Dados: Vetores, Listas, Matrizes e Registros

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**ESTRUTURAS DE DADOS I**

---

## Ramos e sub-pontos

### Ramo 1 — Vetores (Arrays)
- Estrutura **homogênea** (um único tipo de dado)
- **Unidimensional** (uma linha de dados)
- Tamanho **fixo** (estático — definido na criação)
- Índice começa em **0** (posição 0 = primeiro elemento)
- Armazenamento **contíguo** na memória → acesso rápido

### Ramo 2 — Listas
- Estrutura **homogênea** (assim como vetores)
- Tamanho **variável** (dinâmica — cresce e encolhe)
- Inserção e remoção livres em qualquer posição
- Acesso **sequencial** (não direto por índice)
- Pode fragmentar a memória

### Ramo 3 — Vetor vs Lista (comparativo)
- Vetor: tamanho fixo | Lista: tamanho variável
- Vetor: acesso por índice direto | Lista: acesso sequencial
- Vetor: inserção complexa | Lista: inserção livre
- Vetor: memória contígua | Lista: memória fragmentada

### Ramo 4 — Matrizes
- Estrutura **homogênea** (assim como vetores)
- **Bidimensional**: linhas × colunas
- Dois índices: `[linha, coluna]`
- `matriz[0, 0]` = primeiro elemento (linha 0, coluna 0)
- `matriz[2, 3]` = linha 2, coluna 3

### Ramo 5 — Registros
- Estrutura **heterogênea** (tipos de dados diferentes)
- Agrupa campos com nome e tipo específicos
- Funciona como "molde" de uma entidade (ex: Pessoa)
- Acesso via ponto: `pessoa1.nome`, `pessoa1.idade`
- Campos: Nome (String), Idade (Int), Altura (Float)

---

## Dado crítico para o mapa
> Índice de vetores começa em **0** (não em 1!)
> Vetor = **estático** | Lista = **dinâmica**
> Registro = **heterogêneo** | Vetor/Lista/Matriz = **homogêneos**

---

## Questões de prova relevantes
- Variável composta homogênea multidimensional com mesmo identificador e índices → **Matriz** (Gabarito C)
- Imagem com linhas e colunas indexadas → **Matriz** (Gabarito D)
