# Mapa 11 — Funções e Procedimentos

> Matéria: Desenvolvimento de Software | Aula 00 — Lógica de Programação
> Cor: Azul vivo `#2980B9` + Verde neon `#2ECC71`

---

## Tema central
**ROTINAS**

---

## Ramos e sub-pontos

### Ramo 1 — Procedimento
- **Não retorna** nenhum valor ao código
- Apenas executa ações (efeitos colaterais)
- Ex: `Escrever(texto)` — imprime no terminal, sem retorno
- Também chamado de "subprograma sem retorno"

### Ramo 2 — Função
- **Retorna** um valor ao código (usa `Retorne`)
- Resultado pode ser usado em expressões e atribuições
- Ex: `Função exp(a, b)` retorna `a^b`
- Na prática: "funções" = termo genérico para ambos

### Ramo 3 — Parâmetros / Argumentos
- Variáveis **locais** da função (escopo local)
- Listados entre parênteses na declaração
- Recebem valores quando a função é chamada
- Permitem reutilização da função com valores diferentes

### Ramo 4 — Passagem por valor
- **Cópia** do valor da variável é passada
- Modificações dentro da função **não afetam** a variável original
- Tipos primitivos geralmente usam este método
- Exige mais memória (duplica o dado)

### Ramo 5 — Passagem por referência
- **Endereço de memória** da variável é passado
- Modificações dentro da função **afetam** a variável original
- Permite alterar diretamente dados externos à função
- Exige menos memória (não duplica o dado)

---

## Dado crítico para o mapa
> **Procedimento → NÃO retorna valor**
> **Função → RETORNA valor** (usa `Retorne`)
> Passagem por valor → cópia independente | Por referência → endereço compartilhado

---

## Questões de prova relevantes
- Funções: bloco de código com entrada(s) e saída → **Certo**
- `A(i) = FUNC(i)`: saída de FUNC(i) é atribuída a A, não passada como parâmetro → **Errado**
- Passagem por referência: passa ponteiro para local na memória → **Certo** (Gabarito B)
