# Mapa 15 — Bitmap e Estrutura de Arquivos

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**BITMAP E ARQUIVOS**

---

## Ramos e sub-pontos

### Ramo 1 — Bitmap: Definição
- Estrutura de **indexação** em bancos de dados
- Linhas = valores possíveis da coluna indexada
- Colunas = **ROWID** (número de cada tupla)
- Preenche com **0 ou 1** conforme o valor da tupla

### Ramo 2 — Bitmap: Funcionamento
- Cada linha representa um **valor da coluna**
- `1` = tupla possui aquele valor | `0` = não possui
- Consultas usam operações **bit a bit** (muito rápidas)
- Mais eficiente que comparação de strings

### Ramo 3 — Bitmap: Aplicação
- Usado em **SGBDs**: Oracle, PostgreSQL, Teradata
- Indicado para colunas com **baixa cardinalidade** (poucos valores possíveis)
- Ideal para sistemas **OLAP** (analíticos, poucas atualizações)
- Costoso em atualizações: **bits devem ser atualizados**

### Ramo 4 — Estrutura de Arquivos
- Arquivo = coleção de **registros lógicos**
- Registro lógico = sequência de **campos/atributos**
- Três formas de acesso: **sequencial, direto, indexado**
- Acesso sequencial: registros lidos **um após o outro**

### Ramo 5 — Acesso a Arquivos
- **Sequencial**: leitura um a um, indicador avança
- **Direto (aleatório)**: ajusta indicador para posição desejada
- **Indexado**: arquivo como conjunto de registros com **chave**
- Volume crescente exige técnicas sofisticadas de armazenamento

---

## Dado crítico para o mapa
> Bitmap é indicado para colunas com **baixa cardinalidade** (poucos valores possíveis) e ambientes **OLAP**.
> Atualizações são custosas com bitmap — preferível em cenários com **poucos updates**.

---

## Questões de prova relevantes
- Bitmaps são estruturas utilizadas como índices em bancos de dados para facilitar consultas com colunas de pouca cardinalidade. → **Certo**
- O bitmap é indicado principalmente para sistemas OLTP, pois é eficiente em atualizações frequentes. → **Errado**
- Existem três formas de acessar arquivos: sequencial, direta e indexada. → **Certo**
