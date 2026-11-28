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

Quando ele publicou a resposta dele, eu já tinha a minha pronta. Em vez de jogar a minha
fora, comparei as duas: queria saber se eu tinha errado alguma coisa e, se não tinha,
se o caminho dele era mais simples.

| Questão | Como eu fiz | Como ele fez | O que muda de verdade |
|---|---|---|---|
| 1 | `IS NULL` + `email = ''` | igual | nada |
| 2 | `UPPER(TRIM(produto))` | igual | nada |
| 3 | `DATE_TRUNC` + `TO_CHAR` → mês `2026-01` | `EXTRACT(MONTH ...)` → mês `1` | muda o formato da saída: texto com ano contra número solto |
| 4 | `COUNT(*)` e `ROUND(SUM(...), 2)` | `COUNT(v.id)` e `SUM(...)` | eu arredondo na consulta; ele deixa o número cheio |
| 5 | `NOT EXISTS` / `EXISTS` | `LEFT JOIN` + `s.id IS NULL` | o jeito dele repete a venda quando ela tem mais de um status |
| 6 | duas CTEs + `CROSS JOIN` | uma CTE + subconsulta `AVG` | dá o mesmo resultado; o dele é mais curto de ler |
| 7 | view sem `cidade` | view com `TRIM(c.cidade)` e `UPPER(TRIM(c.estado))` | **os dois criam a mesma view `vw_relatorio_vendas`** |

O que eu aprendi: nas questões 3 e 6 o dele é mais curto e resolve igual. Na 5 eu
mantenho o meu, porque o `LEFT JOIN` dele multiplica a linha da venda que tem mais de um
status — no nosso banco isso acontece.

Cuidado ao rodar os dois arquivos no mesmo banco: as duas respostas da 7 usam
`CREATE OR REPLACE VIEW vw_relatorio_vendas`, então vale a que rodou por último. E o
`resolver_exercicios.py` só entende o meu arquivo, porque procura os marcadores
`-- @questao N`; o dele usa `-- QUESTÃO 01 - ...`, então o script ignora.

Detalhes, hashes de conferência e o que ainda não foi trazido:
[`../docs/FONTE_DO_MATERIAL.md`](../docs/FONTE_DO_MATERIAL.md).
