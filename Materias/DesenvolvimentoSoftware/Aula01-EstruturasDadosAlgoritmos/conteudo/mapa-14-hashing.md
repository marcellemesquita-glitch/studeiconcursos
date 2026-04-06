# Mapa 14 — Hashing (Tabelas de Dispersão)

> Matéria: Informática | Aula 01 — Estrutura de Dados e Algoritmos
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**HASHING**

---

## Ramos e sub-pontos

### Ramo 1 — Definição
- Também chamada de **Tabela de Dispersão / Espelhamento**
- Armazena valores associados a **chaves distintas**
- Mapeamento feito por **função de hashing h(x)**
- Acesso **direto ou quase direto** ao elemento

### Ramo 2 — Função de Hashing
- `h(x)` calcula a **posição** onde a chave deve ser inserida
- Exemplo: `h(x) = x MOD 8` para tabela de 8 posições
- `h(k)` = posição **original** da chave k
- Chaves **distintas** → posições únicas (ideal)

### Ramo 3 — Colisão de Chaves
- Duas chaves **x e y colidem** se `h(x) = h(y)`
- Ocorre porque domínio das chaves > posições da tabela
- Por **princípio da casa de pombos**: colisões são inevitáveis
- A função de hashing **não é injetora**

### Ramo 4 — Tratamento de Colisões
- **Hashing Fechado**: elemento ocupa outra posição na mesma tabela
- **Hashing Aberto**: usa estrutura auxiliar (lista encadeada)
- Colisão **não justifica** recusar inserção se há posições livres
- Estratégias: sondagem linear, quadrática, encadeamento

### Ramo 5 — Aplicação
- Indicado para **grande número de dados** com valores variáveis
- Estrutura **não-linear**
- SGBDs usam hashing para **indexação** eficiente
- Acesso muito mais rápido que busca sequencial

---

## Dado crítico para o mapa
> Colisão ocorre quando `h(x) = h(y)` — inevitável quando o domínio das chaves é maior que o tamanho da tabela.
> Hashing é recomendado para **grandes volumes de dados** com faixas de valores variáveis.

---

## Questões de prova relevantes
- A estrutura de dados em que cada elemento é armazenado em um endereço calculado a partir de uma função sobre a chave de busca é a tabela hashing. → **Certo**
- Duas chaves colidem quando a função de hashing produz o mesmo valor para ambas. → **Certo**
- Em uma tabela hashing sem posições livres, deve-se recusar a inserção de chaves que colidem. → **Errado**
