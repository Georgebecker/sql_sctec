# Achados dos testes — SQL SCTEC

O banco é carregado por `inserir_dados.py` com dados da aula **mais** dados gerados.
Parte dos registros gerados veio com inconsistência de propósito (para exercitar
`TRIM`, `UPPER`, `NULL`, `EXISTS`); outra parte não era intencional. Este arquivo
separa uma coisa da outra, mostra **como reproduzir** cada caso e o que eu faria
para corrigir — sem esconder que a correção ainda não foi aplicada.

Todos os números abaixo saíram de consultas executadas em 25/11/2026.

## 1. Status fora do padrão de caixa e espaço

**Sintoma:** o resumo por status mostra `ENTREGUE` duas vezes e `entregue` uma vez
(visível em [05-verificar-dados.png](../img/05-verificar-dados.png)).

**Evidência:**

```sql
SELECT status, COUNT(*)
FROM status_vendas
GROUP BY status
ORDER BY 2 DESC;
```

Três registros fogem do padrão: `pago` (1), `entregue` (1) e `ENTREGUE ` com espaço
no fim (1).

**Correção sugerida:** normalizar na carga e impedir o retorno do problema.

```sql
UPDATE status_vendas
SET status = UPPER(TRIM(status))
WHERE status IS NOT NULL;

ALTER TABLE status_vendas
ADD CONSTRAINT ck_status_normalizado
CHECK (status IS NULL OR status = UPPER(TRIM(status)));
```

## 2. Vendas sem histórico de status e status nulo

**Sintoma:** 14 vendas ficam de fora de qualquer acompanhamento — 13 não têm
nenhuma linha em `status_vendas` e 1 tem a linha com `status` `NULL`.

**Evidência:** é exatamente o resultado da questão 5
([10-questao-05.png](../img/10-questao-05.png)).

```sql
SELECT COUNT(*) FILTER (
           WHERE NOT EXISTS (SELECT 1 FROM status_vendas s WHERE s.venda_id = v.id)
       ) AS sem_registro,
       COUNT(*) FILTER (
           WHERE EXISTS (SELECT 1 FROM status_vendas s
                         WHERE s.venda_id = v.id AND s.status IS NULL)
       ) AS status_nulo
FROM vendas v;
```

**Correção sugerida:** decidir a regra de negócio. Se toda venda precisa nascer com
status, criar a primeira linha junto com a venda (na mesma transação) e tornar
`status_vendas.status` `NOT NULL`.

## 3. Data de status no futuro

**Sintoma:** em 25/11/2026 existem status datados de 26/11, 01/12 e 05/12/2026.
Aparece em [12-questao-07.png](../img/12-questao-07.png), na view ordenada pelas
vendas mais recentes.

**Evidência:**

```sql
SELECT venda_id, status, data_status
FROM status_vendas
WHERE data_status > CURRENT_DATE
ORDER BY data_status;
```

**Correção sugerida:** no gerador, limitar `data_status` ao intervalo entre
`data_venda` e a data atual:

```sql
-- exemplo de regra que a carga deveria respeitar
CHECK (data_status >= data_venda AND data_status <= CURRENT_DATE)
```

`CURRENT_DATE` não pode ser usado em `CHECK` (não é imutável), então a validação
fica no gerador ou em um `TRIGGER BEFORE INSERT/UPDATE`.

## 4. Venda anterior ao cadastro do cliente

**Sintoma:** 77 vendas têm `data_venda` menor que a `data_cadastro` do cliente.
Nenhuma delas é da aula: o gerador sorteia as duas datas de forma independente.

**Evidência:**

```sql
SELECT c.cliente, c.data_cadastro, v.id, v.data_venda
FROM vendas v
JOIN clientes c ON c.id = v.cliente_id
WHERE v.data_venda < c.data_cadastro
ORDER BY v.data_venda
LIMIT 5;
```

**Correção sugerida:** gerar a venda sempre depois do cadastro:
`data_venda = data_cadastro + random(dias)`.

## 5. Vendas sem valor total

**Sintoma:** 9 vendas têm `valor_total` `NULL`. Somam como zero, mas distorcem
médias e contagens de "compra com valor".

**Evidência:**

```sql
SELECT COUNT(*) FROM vendas WHERE valor_total IS NULL;
```

**Correção sugerida:** decidir se venda sem valor pode existir. Se não puder,
preencher na carga (`quantidade * preco`) e avaliar `NOT NULL` na coluna. A questão
6 já contorna o problema com `valor_total IS NOT NULL`.

## 6. Nomes de clientes com espaço duplo e caixa inconsistente

**Sintoma:** `Thiago  Costa` tem dois espaços entre nome e sobrenome e
`fernanda müller` está toda em minúsculas — aparece assim em
[07-questoes-01-02.png](../img/07-questoes-01-02.png) e
[09-questao-04.png](../img/09-questao-04.png).

**Evidência:**

```sql
SELECT cliente FROM clientes
WHERE cliente LIKE '%  %' OR cliente <> INITCAP(cliente);
```

**Correção sugerida:** normalizar na gravação (`TRIM` + `INITCAP` não resolvem
partículas como "de"; para este conjunto, `INITCAP` já basta) e criar um teste que
recuse nome com espaço duplo.

## 7. Produtos com espaço nas pontas

**Sintoma:** 2 produtos guardados como `"  SSD 500GB  "` e
`"suporte para notebook  "`. A questão 2 resolve na leitura com `TRIM`, mas o dado
continua sujo na tabela.

**Evidência:**

```sql
SELECT id, '[' || produto || ']' FROM produtos
WHERE produto <> BTRIM(produto);
```

**Correção sugerida:** `UPDATE produtos SET produto = BTRIM(produto);` e `TRIM` no
`INSERT` do gerador.

## 8. Campos obrigatórios em branco (proposital, para a questão 1)

**Sintoma:** 1 cliente com `cidade` nula, 2 com `idade` nula e 1 com `email` vazio.
Aqui a inconsistência é **de propósito**: é o material da questão 1.

**Evidência:**

```sql
SELECT id, cliente, email, cidade, idade
FROM clientes
WHERE cidade IS NULL OR idade IS NULL OR email = '';
```

**Correção sugerida (quando o exercício terminar):** `email` é a chave de contato;
vale `NOT NULL` + `CHECK (email <> '')`. `cidade` e `idade` podem ficar opcionais,
mas o cadastro deveria pedir o preenchimento.

## O que já está coberto pelas respostas

| Achado | Onde a resposta trata |
|---|---|
| 1 | [Questão 2](../sql/exercicio_sql_respostas.sql) padroniza texto; o status não foi normalizado por não ser pedido |
| 2 | Questão 5 classifica `SEM REGISTRO` e `STATUS NULO` |
| 3 | Questão 7 mantém o dado como está (a view não corrige data) |
| 4 | Nenhuma questão pede; fica registrado como melhoria do gerador |
| 5 | Questão 6 ignora `valor_total` nulo por requisito |
| 6 | Nenhuma questão pede; fica registrado como melhoria |
| 7 | Questão 2 (`TRIM`) e questão 7 (`TRIM` na view) |
| 8 | Questão 1 lista os três casos |
