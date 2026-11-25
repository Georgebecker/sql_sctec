# Telas e capturas — SQL SCTEC

Todas as imagens desta pasta foram geradas a partir da **saída real** dos scripts,
executados em 25/11/2026 com PostgreSQL 18.4 e Python 3.14.6. Nenhuma tela foi
desenhada à mão: o texto da imagem é o mesmo que o terminal mostrou.

As capturas antigas `1.png` e `2.png` registram o VS Code com o projeto aberto e não
fazem parte do roteiro de testes abaixo.

## Testes do banco

### 1. Conexão e estrutura — `03-conexao-e-estrutura.png`

![Terminal mostrando teste_conexao.py, criar_banco.py e criar_tabela.py](../img/03-conexao-e-estrutura.png)

*`python teste_conexao.py` confirma PostgreSQL 18.4 e o banco `sctec_estudos`;
`criar_banco.py` avisa que o banco já existe (pode rodar de novo sem medo) e
`criar_tabela.py` garante as quatro tabelas.*

### 2. Carga de dados — `04-inserir-dados.png`

![Terminal mostrando inserir_dados.py com as contagens por tabela](../img/04-inserir-dados.png)

*`inserir_dados.py` esvazia e recarrega as tabelas: 80 clientes, 30 produtos,
230 vendas e 653 status. Os números "da aula" e "gerados" aparecem separados, então
dá para saber de onde veio cada linha.*

### 3. Verificação do banco — `05-verificar-dados.png`

![Terminal mostrando contagens e três consultas com JOIN](../img/05-verificar-dados.png)

*`verificar_dados.py` conta as linhas, mostra o top 5 de clientes, a situação das
últimas vendas e o resumo por status. Repare que `ENTREGUE` aparece duas vezes e
`entregue` uma vez: é o achado nº 1 de [ACHADOS.md](ACHADOS.md).*

### 4. Erro explicado, não despejado — `06-erro-amigavel.png`

![Terminal com DB_HOST inacessível e mensagem em português](../img/06-erro-amigavel.png)

*Com `DB_HOST` apontando para um IP inalcançável, o programa não mostra stack trace:
diz o que aconteceu, o serviço que deve ser iniciado e o detalhe técnico em uma linha.*

## Exercícios resolvidos

### 5. Questões 01 e 02 — `07-questoes-01-02.png`

![Terminal com as questões 1 e 2 e seus resultados](../img/07-questoes-01-02.png)

*Questão 1: os três clientes com cidade/idade nulas ou e-mail vazio. Questão 2:
`TRIM` + `UPPER` geram `produto_tratado` sem tocar no dado original.*

### 6. Questão 03 — `08-questao-03.png`

![Terminal com vendas por mês em 2026](../img/08-questao-03.png)

*Vendas e faturamento por mês em 2026. `DATE_TRUNC` agrupa o mês e `SUM` ignora os
`valor_total` nulos sem precisar de `CASE`.*

### 7. Questão 04 — `09-questao-04.png`

![Terminal com o ranking de clientes acima de R$ 2.000](../img/09-questao-04.png)

*Clientes com mais de R$ 2.000 em 2026. O `HAVING` filtra depois da soma — `WHERE`
não enxerga o resultado de `SUM()`.*

### 8. Questão 05 — `10-questao-05.png`

![Terminal com as 14 vendas sem status ou com status nulo](../img/10-questao-05.png)

*As 14 vendas problemáticas: 13 sem nenhuma linha em `status_vendas` e 1 com
`status` `NULL`. O `CASE` transforma cada caso em `SEM REGISTRO` ou `STATUS NULO`.*

### 9. Questão 06 — `11-questao-06.png`

![Terminal com clientes acima da média de gastos](../img/11-questao-06.png)

*Duas CTEs: a primeira soma o gasto por cliente; a segunda calcula a média desses
totais. A lista final tem só quem gastou acima da média (26 de 51 clientes).*

### 10. Questão 07 — `12-questao-07.png`

![Terminal criando a view e consultando as vendas mais recentes](../img/12-questao-07.png)

*A view `vw_relatorio_vendas` junta as quatro tabelas, mantém vendas sem status e
ordena pelas mais recentes. Os 666 registros revelam `data_status` no futuro
(01/12/2026 e 05/12/2026) — achado nº 3 de [ACHADOS.md](ACHADOS.md).*
