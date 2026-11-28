# SQL SCTEC

Estudo de SQL na prática: crio o banco no PostgreSQL, monto as tabelas e carrego
dados de vendas para treinar consultas. Nada de exemplo solto — o banco roda na
minha máquina.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-4169E1?logo=postgresql&logoColor=white)
![Licença](https://img.shields.io/badge/licen%C3%A7a-uso%20restrito%20a%20alunos%20SCTEC-orange)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)

## Classificação

| Campo | Valor |
|---|---|
| **Propósito** | Praticar SQL de verdade em um banco de vendas local: criar, carregar, conferir e responder exercícios com dado real. |
| **Maturidade** | MVP local — os scripts rodam de ponta a ponta; sem CI e sem suíte de testes automatizada. |
| **O que está sendo treinado** | DDL/DML, `JOIN`, `NULL`, agregação, CTE, `VIEW` e mensagem de erro que ensina em vez de assustar. |
| **Quem usaria** | Iniciante em SQL/Python que quer um banco real para treinar; quem procura um exemplo de carga local com diagnóstico. |
| **Licença** | Uso restrito aos alunos do curso SCTEC — **não é open source**; ver [LICENSE](LICENSE). |

## Metodologia Loop

O projeto nasceu do modelo [`projeto_loop`](https://github.com/Georgebecker/projeto_loop) e usa
**Loop Engineering**: hipótese → mudança pequena → teste → métrica → ACEITO/REJEITADO.
Este projeto não foi feito no "achismo": cada consulta foi executada e conferida contra o
banco. O contrato (`program.md`) e a configuração de máquina (`config_loop.json`) vivem em
[`meu-loop-agente/`](meu-loop-agente/).

## O que tem aqui

```text
sql/                    aulas, exercício, respostas minhas e a resolução do professor
meu-loop-agente/        contrato e verificador do Loop Engineering
docs/                   TELAS.md, ACHADOS.md e FONTE_DO_MATERIAL.md
material_professor/     módulos do curso copiados do repositório do professor
img/                    capturas reais do terminal
config.py               conexão com o PostgreSQL, valores lidos do .env
teste_conexao.py        o Python fala com o banco?
criar_banco.py          cria o banco sctec_estudos, se ainda não existir
criar_tabela.py         clientes, produtos, vendas e status_vendas
inserir_dados.py        base da aula + volume gerado
verificar_dados.py      contagens e consultas de exemplo
resolver_exercicios.py  executa as 7 respostas e mostra o resultado
consulta_sqlalchemy.py  leva a view para um DataFrame (SQLAlchemy + pandas)
pipeline_criar_banco.py banco sctec_pipeline + tabelas raw_* e silver_* (ETL)
pipeline_extrair.py     baixa/abre o zip e carrega os CSVs na camada RAW
pipeline_transformar.py converte RAW em SILVER (data, valor, total, duração)
pipeline_analisar.py    4 perguntas de negócio + gráficos em saidas/pipeline/
pipeline_dados_teste.py gera um zip pequeno no formato do professor, para testar
```

## Como rodar

Requisitos: PostgreSQL 18 (testado no 18.4) e Python 3.8+ (testado no 3.14.6).

```powershell
pip install -r requirements.txt
python teste_conexao.py     # o Python fala com o banco?
python criar_banco.py       # cria o banco sctec_estudos
python criar_tabela.py      # clientes, produtos, vendas e status_vendas
python inserir_dados.py     # base da aula + volume gerado
python verificar_dados.py   # contagens e consultas de exemplo
python resolver_exercicios.py            # as 7 questões
python resolver_exercicios.py -q 5       # só a questão 5
python resolver_exercicios.py -q 7 --mostrar-sql
python consulta_sqlalchemy.py             # view no pandas (10 linhas)
python consulta_sqlalchemy.py --limite 50 # ...ou mais linhas
```

A senha fica em `DB_SENHA`, no meu `.env` (nunca versionado). Se o serviço estiver
parado: `services.msc > postgresql-x64-18 > Iniciar` (precisa de administrador).
Para ver o estado do ciclo: `python meu-loop-agente/verificar_iteracao.py estado`
(guia em [`meu-loop-agente/README.md`](meu-loop-agente/README.md)).

## Capturas

![Terminal confirmando PostgreSQL 18.4 e as quatro tabelas](img/03-conexao-e-estrutura.png)

*`teste_conexao.py` → `criar_banco.py` → `criar_tabela.py`: conexão, banco e tabelas prontos.*

![Terminal com contagens e três consultas de exemplo](img/05-verificar-dados.png)

*`verificar_dados.py` conta as linhas e roda três consultas com `JOIN`. O `ENTREGUE`
repetido no resumo é um dos problemas encontrados.*

![Terminal com erro de conexão explicado em português](img/06-erro-amigavel.png)

*Com `DB_HOST` inacessível, o programa explica o que falhou e o que fazer — sem stack trace.*

![Terminal com o ranking de clientes acima de R$ 2.000](img/09-questao-04.png)

*Questão 4: `JOIN` + `GROUP BY` + `HAVING SUM(...) > 2000`, ordenado pelo maior gasto.*

![Terminal criando a view e consultando as vendas mais recentes](img/12-questao-07.png)

*Questão 7: a view `vw_relatorio_vendas` mantém vendas sem status e revela datas de
status no futuro.*

As outras cinco capturas, com legenda, estão em [`docs/TELAS.md`](docs/TELAS.md).

## Exercícios resolvidos

As sete questões de [`sql/exercicio_sql.sql`](sql/exercicio_sql.sql) estão respondidas em
[`sql/exercicio_sql_respostas.sql`](sql/exercicio_sql_respostas.sql) e podem ser executadas
uma a uma com `resolver_exercicios.py`.

O professor publicou a resolução dele em
[`sql/exercicio_sql_resolvido.sql`](sql/exercicio_sql_resolvido.sql) (26/11/2026). Comparei
com a minha, questão por questão, e anotei onde o caminho dele é melhor — está em
[`sql/LEIA-ME.md`](sql/LEIA-ME.md).

1. **Dados ausentes** — `IS NULL` + `email = ''`, ordenado por cliente.
2. **Texto** — `TRIM` + `UPPER` geram `produto_tratado` sem alterar a tabela.
3. **Vendas por período** — `DATE_TRUNC` do mês e `SUM` que ignora nulos.
4. **Vendas por cliente** — `JOIN` + `HAVING SUM(...) > 2000`.
5. **Status faltando** — `NOT EXISTS`/`EXISTS` + `CASE` (`SEM REGISTRO` / `STATUS NULO`).
6. **Acima da média** — duas CTEs: gasto por cliente e média dos totais.
7. **View** — `vw_relatorio_vendas` com `LEFT JOIN` e `COALESCE`.

## Pipeline de dados avançado (ETL em camadas)

É o módulo novo do professor, que eu adaptei para rodar daqui: baixa um zip de CSV, joga
o texto cru na camada **RAW**, converte para **SILVER** (data, valor, total, duração) e
responde quatro perguntas com gráfico. O banco é separado (`sctec_pipeline`), com o mesmo
usuário e senha do projeto — só o nome muda.

```powershell
python pipeline_criar_banco.py     # cria o banco e as 8 tabelas
python pipeline_extrair.py         # zip do Drive -> camada RAW
python pipeline_transformar.py     # RAW -> SILVER
python pipeline_analisar.py        # gráficos em saidas/pipeline/
```

Se o download do Drive falhar (foi o que aconteceu aqui), dá para testar sem ele:

```powershell
python pipeline_dados_teste.py                         # zip pequeno, no mesmo formato
python pipeline_extrair.py --zip data/raw/bases_teste.zip
python pipeline_transformar.py
python pipeline_analisar.py
```

Rodar extrair/transformar duas vezes **não duplica** nada: a extração faz `TRUNCATE` e a
transformação limpa a SILVER antes de encher de novo. Conferi rodando duas vezes — as
contagens ficaram iguais.

## Achados dos testes

Os testes acharam problemas **no dado**, não no código. Cada um tem consulta de
reprodução e correção sugerida em [`docs/ACHADOS.md`](docs/ACHADOS.md):

- 3 status fora do padrão (`pago`, `entregue`, `ENTREGUE `) quebram o resumo por status.
- 13 vendas sem histórico de status e 1 com `status` nulo.
- 3 status com data futura (até 05/12/2026, com "hoje" em 25/11/2026).
- 77 vendas anteriores à data de cadastro do cliente.
- 9 vendas com `valor_total` nulo.
- 2 produtos com espaço nas pontas, 2 nomes com espaço duplo e 1 em minúsculas.
- 1 cliente com `cidade` nula, 2 com `idade` nula e 1 com `email` vazio (este é proposital).

## 🚀 Convite à interação

**Iniciantes:** rode os scripts e tente quebrar as consultas. As tarefas com a tag
`good first issue` existem para isso — melhorar uma mensagem de erro, escrever um teste
simples — e eu reviso e ajudo no PR.

**Colegas de programação:** achou um `JOIN` que pode virar CTE, uma consulta mais rápida
ou um caso de dado que eu não previ? Abra uma Issue ou mande um PR. Os achados de
[`docs/ACHADOS.md`](docs/ACHADOS.md) são um bom ponto de partida.

**Recrutadores e visitantes:** este é um projeto real de estudo, com código, banco local,
capturas de terminal e registro honesto de limitações — não um tutorial copiado.

## Transparência e limitações

- É um **MVP local**: depende de um PostgreSQL na minha máquina; não há deploy nem CI.
- As inconsistências de [ACHADOS.md](docs/ACHADOS.md) **não foram corrigidas** — parte é
  material do exercício. Corrigir o gerador é o próximo ciclo.
- A view `vw_relatorio_vendas` devolve uma linha por status da venda (666 linhas para 230
  vendas); quem for somar `valor_total` nela precisa agrupar por venda.
- A senha do banco fica só no `.env` (fora do git); não há autenticação de aplicação.
- Não existe suíte automatizada: a verificação é feita pelos scripts e comparada com a
  saída documentada em [`docs/TELAS.md`](docs/TELAS.md).
- `consulta_sqlalchemy.py` eu testei até onde dava com o banco parado: sintaxe, ajuda,
  argumento inválido e o aviso de conexão recusada. Para provar que o caminho
  pandas + SQLAlchemy funciona, montei um SQLite temporário e rodei a mesma chamada. O
  que **não** foi testado é rodar contra este banco: o serviço PostgreSQL estava parado e
  eu não tinha permissão de administrador para iniciar.

- O pipeline avançado foi validado com **dado sintético** (40 viagens, 65 gastos, 40
  embarques, 53 trechos), porque o download do zip do Google Drive é bloqueado na minha
  rede. O código roda igual com o dado real — o que falta é o arquivo em
  `data/raw/bases.zip`. Os números dos gráficos atuais não representam viagens reais.

## Créditos e fonte do material

O material de aula vem do professor **Clebson Souza**, no repositório
[`clebsonsouza-ctrl/analise_dados_python_t7`](https://github.com/clebsonsouza-ctrl/analise_dados_python_t7),
pasta [`SQL/`](https://github.com/clebsonsouza-ctrl/analise_dados_python_t7/tree/main/SQL),
do curso **Análise de Dados com Python — Turma 7**.

- **Copiados sem alteração:** `comandos_essenciais.sql`, `comandos_avancados.sql`,
  `criar_atualizar_alterar_deletar.sql`, `exercicio_sql.sql`, `exercicio_sql_resolvido.sql`
  (a resolução **dele**) e `relacao_tabelas.png`. Conferi pelo hash, arquivo por arquivo —
  como fiz e o que deu está em [docs/FONTE_DO_MATERIAL.md](docs/FONTE_DO_MATERIAL.md).
- **Escritos por mim, a partir dessa base:** os scripts Python, as respostas do
  exercício, o volume gerado, as capturas e a documentação.
- **Outros módulos do curso:** as 12 pastas (`conexao_postgresql`, `modulo_pandas`,
  `pipeline_de_dados_avançado`, `web_scraping` e companhia) estão em
  [`material_professor/`](material_professor) — 63 arquivos, uns 17,3 MB, copiados sem
  alteração. Cada pasta tem um `ATUALIZADO_EM.txt` dizendo quando ele mexeu nela pela
  última vez; a tabela com todas as datas está em
  [`material_professor/LEIA-ME.md`](material_professor/LEIA-ME.md).

O repositório do professor não declara licença, então o material dele aparece aqui só com
crédito e link para a origem. Mexi em uma coisa só: tirei a senha que vinha escrita no
`config.py` e não copiei o `.env` dele. O motivo está em
[material_professor/LEIA-ME.md](material_professor/LEIA-ME.md).

## Licença

Só aluno do curso SCTEC (Análise de Dados com Python — Turma 7) pode usar, e para estudo
pessoal. Não é open source: ninguém pode vender nem repassar para quem não é do curso. O
texto completo, em português e inglês, está em [LICENSE](LICENSE).

O material do professor Clebson Souza **não** entra nessa licença — continua sendo dele e
está aqui só como apoio de estudo.

## Origem

Nasceu do modelo `projeto_loop` e segue o Loop Engineering: cada mudança é uma
hipótese pequena, testada e medida antes de entrar.

---
**George Herman Becker** · [LinkedIn](https://www.linkedin.com/in/georgehbecker/) · [Buy Me a Coffee](https://buymeacoffee.com/georgehbecker)
PIX: `a8b68e14-edfe-4450-88f2-c2af4aca2a6c`

## Tags sugeridas (GitHub topics)

```text
python
sql
postgresql
data-analysis
loop-engineering
dados-didaticos
```
