# SQL SCTEC

Eu queria aprender SQL sem decorar comando solto. Então montei um banco de verdade na
minha máquina, carreguei dados de vendas, respondi os exercícios da aula e, no fim, subi
um pipeline em camadas (RAW → SILVER → gráfico). Tudo roda local, e o que não roda está
escrito na seção de limitações.

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-18-4169E1?logo=postgresql&logoColor=white)
![Licença](https://img.shields.io/badge/licen%C3%A7a-uso%20restrito%20a%20alunos%20SCTEC-orange)
![Status](https://img.shields.io/badge/status-MVP%20local-yellow)

## Classificação

| Campo | Valor |
|---|---|
| **Propósito** | Praticar SQL e ETL em um banco local: criar, carregar, conferir, resolver exercício e transformar dado cru em camada tratada. |
| **Maturidade** | MVP local — os scripts rodam de ponta a ponta; sem CI e sem suíte automatizada. |
| **O que está sendo treinado** | DDL/DML, `JOIN`, `NULL`, agregação, CTE, `VIEW`, mensagem de erro que ensina e ETL em camadas. |
| **Quem usaria** | Iniciante em SQL/Python que quer um banco real para treinar; quem quer ver um ETL simples de ponta a ponta. |

## Metodologia Loop

O projeto nasceu do modelo [`projeto_loop`](https://github.com/Georgebecker/projeto_loop)
e usa **Loop Engineering**: hipótese → mudança pequena → teste → métrica →
ACEITO/REJEITADO. Nada foi escrito no "achismo": cada consulta foi executada e conferida
contra o banco, e cada erro que encontrei está registrado abaixo. O contrato está em
[`meu-loop-agente/`](meu-loop-agente/).

## O que tem aqui

Do mais simples ao mais completo: banco de vendas, exercício da aula, leitura com pandas
e um pipeline em camadas (CSV → RAW → SILVER → gráfico).

```text
sql/                      aulas do professor, enunciado, minhas respostas e a resolução dele
pipeline_*.py             ETL em camadas (criar banco, extrair, transformar, analisar)
config.py                 conexão com o PostgreSQL, valores lidos do .env
teste_conexao.py          o Python fala com o banco?
criar_banco.py            cria o banco sctec_estudos
criar_tabela.py           clientes, produtos, vendas e status_vendas
inserir_dados.py          base da aula + volume gerado
verificar_dados.py        contagens e consultas de exemplo
resolver_exercicios.py    executa as 7 respostas
consulta_sqlalchemy.py    view no pandas (SQLAlchemy)
material_professor/       módulos do curso copiados do repositório do professor
docs/                     ACHADOS.md, TELAS.md, FONTE_DO_MATERIAL.md, AMBIENTE.md
img/                      capturas reais do terminal
```

## Como rodar

Requisitos: PostgreSQL 18 (testei no 18.4) e Python 3.8+ (testei no 3.14.6).

```powershell
pip install -r requirements.txt
python teste_conexao.py          # o Python fala com o banco?
python criar_banco.py            # cria o banco sctec_estudos
python criar_tabela.py           # as quatro tabelas
python inserir_dados.py          # base da aula + volume gerado
python verificar_dados.py        # contagens e três consultas com JOIN
python resolver_exercicios.py    # as 7 questões
python consulta_sqlalchemy.py    # a view no pandas
```

O pipeline avançado usa um banco separado (`sctec_pipeline`), com o mesmo usuário e senha:

```powershell
python pipeline_criar_banco.py   # banco + 8 tabelas (raw_* e silver_*)
python pipeline_extrair.py       # zip do Drive -> camada RAW
python pipeline_transformar.py   # RAW -> SILVER
python pipeline_analisar.py      # gráficos em saidas/pipeline/
```

A senha fica em `DB_SENHA`, no meu `.env` (nunca versionado). Se o serviço estiver
parado e você não tiver administrador, o passo a passo que funciona está em
[`docs/AMBIENTE.md`](docs/AMBIENTE.md) — inclusive como subir um cluster de teste em
outra porta sem atrapalhar a 5432.

## O que deu errado no caminho (e como resolvi)

Prefiro deixar isso escrito a fingir que deu tudo certo de primeira:

| Problema | O que tentei | Como resolvi |
|---|---|---|
| PostgreSQL parado e sem permissão de administrador | `Start-Service` — negado | subi o cluster pelo `pg_ctl`; para testar sem atrapalhar a porta do serviço, usei outra porta |
| O material do professor trazia a senha do banco escrita no `config.py` | copiar como veio | troquei por leitura de `DB_SENHA` e deixei só o `.env.example` sem valores |
| O gancho de pré-commit bloqueava `.env.example` | rodar o commit de novo | era o "ç" de "avançado": o git entregava o caminho entre aspas e a comparação falhava. Corrigi nos dois ganchos |
| O Drive bloqueou o download dos dados do pipeline | `gdown`, duas vezes | criei um gerador de zip de teste no mesmo formato (`pipeline_dados_teste.py`) |
| O `.env` ficou com duas linhas `DB_PORTA` | conferir qual vencia | o `dotenv` usa a última; deixei só a 5432 e a alternativa comentada |
| Meu script criava as tabelas e não fazia nada | rodar com saída completa | faltava a linha `if __name__ == "__main__": main()` — corrigi nos cinco scripts |
| A view devolve 666 linhas para 230 vendas | somar direto | é uma linha por status: quem for somar precisa agrupar por venda |

## O que os dados me mostraram

O volume gerado veio de propósito com sujeira, para treinar `TRIM`, `UPPER`, `NULL` e
`EXISTS`. Cada achado tem a consulta que reproduz e a correção sugerida em
[`docs/ACHADOS.md`](docs/ACHADOS.md):

- 3 status fora do padrão (`pago`, `entregue`, `ENTREGUE `).
- 14 vendas sem acompanhamento: 13 sem histórico e 1 com `status` nulo.
- 3 status com data futura e 77 vendas anteriores ao cadastro do cliente.
- 9 vendas sem `valor_total`; 2 produtos com espaço nas pontas; 1 nome todo em minúsculas.

## Capturas

![Terminal confirmando PostgreSQL 18.4 e as quatro tabelas](img/03-conexao-e-estrutura.png)

*`teste_conexao.py` → `criar_banco.py` → `criar_tabela.py`: conexão, banco e tabelas prontos.*

![Terminal com contagens e três consultas de exemplo](img/05-verificar-dados.png)

*`verificar_dados.py` conta as linhas e roda três consultas com `JOIN`. O `ENTREGUE` repetido é um dos problemas encontrados.*

![Terminal com erro de conexão explicado em português](img/06-erro-amigavel.png)

*Com `DB_HOST` inacessível, o programa explica o que falhou e o que fazer — sem stack trace.*

![Terminal com o ranking de clientes acima de R$ 2.000](img/09-questao-04.png)

*Questão 4: `JOIN` + `GROUP BY` + `HAVING SUM(...) > 2000`, ordenado pelo maior gasto.*

![Terminal criando a view e consultando as vendas mais recentes](img/12-questao-07.png)

*Questão 7: a view `vw_relatorio_vendas` mantém vendas sem status e revela datas no futuro.*

As outras cinco capturas, com legenda, estão em [`docs/TELAS.md`](docs/TELAS.md).

## 🚀 Convite à interação

**Iniciantes:** rode os scripts e tente quebrar as consultas. As tarefas com a tag
`good first issue` existem para isso — melhorar uma mensagem de erro, escrever um teste
simples. Eu reviso e ajudo no PR.

**Colegas de programação:** achou um `JOIN` que pode virar CTE, uma consulta mais rápida
ou um caso de dado que eu não previ? Abra uma Issue ou mande um PR. Os achados de
[`docs/ACHADOS.md`](docs/ACHADOS.md) são um bom ponto de partida.

**Recrutadores e visitantes:** este é um projeto real de estudo, com banco local, ETL,
capturas de terminal e registro honesto do que ainda não funciona — não um tutorial
copiado.

## Transparência e limitações

- É um **MVP local**: depende de um PostgreSQL na minha máquina; sem deploy e sem CI.
- Os achados de dados **não foram corrigidos** — parte é o exercício. Corrigir o gerador
  é o próximo ciclo.
- O pipeline avançado foi validado com **dado sintético** (40 viagens), porque o download
  do Drive é bloqueado na minha rede. O código roda igual com o dado real; o que falta é
  o arquivo em `data/raw/bases.zip`.
- A senha do banco fica só no `.env`, fora do git; não há autenticação de aplicação.
- Não existe suíte automatizada: a verificação é pelos scripts, comparada com
  [`docs/TELAS.md`](docs/TELAS.md).

## Licença

Uso restrito aos alunos do curso SCTEC (Análise de Dados com Python — Turma 7), para
estudo pessoal — texto completo em [LICENSE](LICENSE). O material do professor Clebson
Souza **não** entra nessa licença: continua sendo dele, e está aqui só como apoio de
estudo ([`docs/FONTE_DO_MATERIAL.md`](docs/FONTE_DO_MATERIAL.md)).

## Apoio

Se este projeto te ajudar a estudar, o café ajuda a manter os ciclos:

[Buy Me a Coffee](https://buymeacoffee.com/georgehbecker) · PIX:
`a8b68e14-edfe-4450-88f2-c2af4aca2a6c` · [LinkedIn](https://www.linkedin.com/in/georgehbecker/)

---
**George Herman Becker**

## Tags sugeridas (GitHub topics)

```text
python
sql
postgresql
data-analysis
etl
loop-engineering
```