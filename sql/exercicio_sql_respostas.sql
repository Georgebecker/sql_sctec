-- ============================================================
-- RESPOSTAS DO EXERCÍCIO (sql/exercicio_sql.sql)
-- ============================================================
--
-- Exercício original do professor Clebson Souza
-- (github.com/clebsonsouza-ctrl/analise_dados_python_t7, pasta SQL/).
-- As consultas abaixo são minhas; o enunciado é dele.
--
--
-- Cada bloco começa com um marcador "-- @questao N | título".
-- O script resolver_exercicios.py lê este arquivo, encontra os
-- marcadores e executa o bloco correspondente. Assim a resposta
-- que aparece na tela é exatamente a que está escrita aqui.
--
-- Ordem de leitura: cada consulta resolve UMA questão, com os
-- comentários explicando a escolha — não só o SQL pronto.

-- ============================================================
-- @questao 1 | Identificação de dados ausentes
-- ============================================================
-- Três inconsistências diferentes, uma única lista: o `OR` junta
-- os casos e o `IS NULL` é o teste certo para "campo vazio de
-- verdade" (o operador `= NULL` nunca funciona, porque NULL não
-- é igual nem a si mesmo). Já `email = ''` pega a string vazia,
-- que é diferente de NULL: o campo foi preenchido com nada.
SELECT id,
       cliente,
       email,
       cidade,
       idade
FROM clientes
WHERE cidade IS NULL
   OR idade IS NULL
   OR email = ''
ORDER BY cliente;

-- ============================================================
-- @questao 2 | Tratamento de dados textuais
-- ============================================================
-- TRIM corta os espaços das pontas ("  SSD 500GB  " vira
-- "SSD 500GB") e UPPER deixa tudo em maiúsculas. As duas funções
-- são aplicadas na mesma expressão para gerar a coluna nova
-- produto_tratado, sem alterar o dado original da tabela.
SELECT id,
       produto,
       preco,
       UPPER(TRIM(produto)) AS produto_tratado
FROM produtos
ORDER BY produto_tratado;

-- ============================================================
-- @questao 3 | Análise de vendas por período
-- ============================================================
-- DATE_TRUNC('month', data_venda) "achata" a data para o
-- primeiro dia do mês: assim todas as vendas de janeiro caem no
-- mesmo grupo. O filtro usa >= 01/01/2026 e < 01/01/2027 em vez
-- de BETWEEN, porque uma data com hora no último dia do ano
-- ficaria de fora do BETWEEN.
-- SUM já ignora NULL; o COALESCE só garante 0 quando o mês não
-- tem nenhum valor — nunca "vazio" na tela.
SELECT TO_CHAR(DATE_TRUNC('month', data_venda), 'YYYY-MM') AS mes,
       COUNT(*)                                           AS total_vendas,
       ROUND(COALESCE(SUM(valor_total), 0), 2)            AS faturamento
FROM vendas
WHERE data_venda >= DATE '2026-01-01'
  AND data_venda <  DATE '2027-01-01'
GROUP BY 1
ORDER BY 1;

-- ============================================================
-- @questao 4 | Análise de vendas por cliente
-- ============================================================
-- JOIN (e não LEFT JOIN) porque só interessa cliente que tem
-- venda. O HAVING filtra DEPOIS da soma: é o equivalente ao WHERE
-- para resultados de grupo — WHERE não enxerga SUM().
SELECT c.cliente,
       c.estado,
       COUNT(*)                     AS total_compras,
       ROUND(SUM(v.valor_total), 2) AS total_gasto
FROM clientes c
JOIN vendas v ON v.cliente_id = c.id
WHERE v.data_venda >= DATE '2026-01-01'
  AND v.data_venda <  DATE '2027-01-01'
GROUP BY c.id, c.cliente, c.estado
HAVING SUM(v.valor_total) > 2000
ORDER BY total_gasto DESC;

-- ============================================================
-- @questao 5 | Identificação de vendas sem status
-- ============================================================
-- São dois problemas diferentes:
--   * "SEM REGISTRO" = nenhuma linha em status_vendas;
--   * "STATUS NULO"  = existe linha, mas o campo status é NULL.
-- O EXISTS/NOT EXISTS responde "existe pelo menos uma linha?" sem
-- multiplicar o resultado, o que o LEFT JOIN faria se a venda
-- tivesse vários status. O LEFT JOIN continua aqui para trazer o
-- texto do status quando ele existe.
SELECT v.id           AS id_venda,
       v.data_venda,
       TRIM(c.cliente) AS cliente,
       TRIM(p.produto) AS produto,
       s.status,
       CASE
           WHEN NOT EXISTS (
               SELECT 1 FROM status_vendas s2 WHERE s2.venda_id = v.id
           ) THEN 'SEM REGISTRO'
           WHEN EXISTS (
               SELECT 1 FROM status_vendas s3
               WHERE s3.venda_id = v.id AND s3.status IS NULL
           ) THEN 'STATUS NULO'
       END            AS situacao_status
FROM vendas v
JOIN clientes c ON c.id = v.cliente_id
JOIN produtos p ON p.id = v.produto_id
LEFT JOIN status_vendas s ON s.venda_id = v.id
WHERE NOT EXISTS (
          SELECT 1 FROM status_vendas s2 WHERE s2.venda_id = v.id
      )
   OR EXISTS (
          SELECT 1 FROM status_vendas s3
          WHERE s3.venda_id = v.id AND s3.status IS NULL
      )
ORDER BY v.id;

-- ============================================================
-- @questao 6 | Clientes com gastos acima da média
-- ============================================================
-- A CTE gasto_por_cliente é um "rascunho" que só existe durante a
-- consulta: primeiro soma o gasto de cada cliente; depois a CTE
-- media calcula a média desses totais. Sem a CTE seria preciso
-- repetir a mesma subconsulta duas vezes.
-- O filtro valor_total IS NOT NULL atende ao requisito 5: venda
-- sem valor não entra na conta do cliente.
WITH gasto_por_cliente AS (
    SELECT c.id,
           c.cliente,
           c.estado,
           SUM(v.valor_total) AS total_gasto
    FROM clientes c
    JOIN vendas v ON v.cliente_id = c.id
    WHERE v.data_venda >= DATE '2026-01-01'
      AND v.data_venda <  DATE '2027-01-01'
      AND v.valor_total IS NOT NULL
    GROUP BY c.id, c.cliente, c.estado
),
media AS (
    SELECT AVG(total_gasto) AS media_gasto
    FROM gasto_por_cliente
)
SELECT g.cliente,
       g.estado,
       ROUND(g.total_gasto, 2) AS total_gasto
FROM gasto_por_cliente g
CROSS JOIN media m
WHERE g.total_gasto > m.media_gasto
ORDER BY g.total_gasto DESC;

-- ============================================================
-- @questao 7 | Criação de view para análise de vendas
-- ============================================================
-- A VIEW é uma consulta com nome guardado no banco: como um
-- "filme" que se assiste sempre atualizado, sem copiar os dados.
-- CREATE OR REPLACE deixa rodar de novo sem erro.
-- TRIM nos nomes, COALESCE no status e LEFT JOIN para manter as
-- vendas sem histórico de status. Sem GROUP BY, como pedido.
CREATE OR REPLACE VIEW vw_relatorio_vendas AS
SELECT v.id                AS id_venda,
       v.data_venda,
       TRIM(c.cliente)     AS cliente,
       c.estado,
       TRIM(p.produto)     AS produto,
       p.preco,
       v.quantidade,
       v.valor_total,
       COALESCE(s.status, 'SEM STATUS') AS status,
       s.data_status
FROM vendas v
JOIN clientes c ON c.id = v.cliente_id
JOIN produtos p ON p.id = v.produto_id
LEFT JOIN status_vendas s ON s.venda_id = v.id;

-- Consulta final da view, das vendas mais recentes para as antigas.
SELECT *
FROM vw_relatorio_vendas
ORDER BY data_venda DESC, id_venda DESC;
