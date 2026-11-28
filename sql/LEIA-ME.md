# Material do professor

Os arquivos `.sql` e o diagrama desta pasta foram copiados **sem alteração** de
[`clebsonsouza-ctrl/analise_dados_python_t7`](https://github.com/clebsonsouza-ctrl/analise_dados_python_t7),
pasta `SQL/`, do professor **Clebson Souza** (curso Análise de Dados com Python —
Turma 7).

Arquivos meus nesta pasta: `exercicio_sql_respostas.sql` (as minhas respostas),
`LEIA-ME.md` (este guia) e `ATUALIZADO_EM.txt` (data da última atualização dele).
O resto é dele — inclusive `exercicio_sql_resolvido.sql`, a resolução que **ele**
publicou em 26/11/2026.

## Duas resoluções do mesmo exercício

| Questão | Minha resposta | Resolução do professor | O que muda |
|---|---|---|---|
| 1 | `IS NULL` + `email = ''` | igual | nada |
| 2 | `UPPER(TRIM(produto))` | igual | nada |
| 3 | `DATE_TRUNC` + `TO_CHAR` → mês `2026-01` | `EXTRACT(MONTH ...)` → mês `1` | formato da saída (texto × número) |
| 4 | `COUNT(*)` e `ROUND(SUM(...), 2)` | `COUNT(v.id)` e `SUM(...)` | arredondamento explícito |
| 5 | `NOT EXISTS` / `EXISTS` | `LEFT JOIN` + `s.id IS NULL` | o `LEFT JOIN` dele repete a venda se ela tiver mais de um status |
| 6 | duas CTEs + `CROSS JOIN` | uma CTE + subconsulta `AVG` | mesmo resultado, leitura diferente |
| 7 | view sem `cidade` | view com `TRIM(c.cidade)` e `UPPER(TRIM(c.estado))` | **as duas criam a mesma view `vw_relatorio_vendas`** |

Atenção ao rodar os dois arquivos no mesmo banco: as duas respostas da questão 7 usam
`CREATE OR REPLACE VIEW vw_relatorio_vendas`, então a última executada é a que fica
valendo. O `resolver_exercicios.py` lê só o meu arquivo (procura os marcadores
`-- @questao N`); o do professor usa o cabeçalho `-- QUESTÃO 01 - ...` e não é lido por ele.

Detalhes, hashes de conferência e o que ainda não foi trazido:
[`../docs/FONTE_DO_MATERIAL.md`](../docs/FONTE_DO_MATERIAL.md).
