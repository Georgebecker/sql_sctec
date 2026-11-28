# Material do professor Clebson Souza

Cópia fiel das pastas do curso que ficam em
[`clebsonsouza-ctrl/analise_dados_python_t7`](https://github.com/clebsonsouza-ctrl/analise_dados_python_t7),
na versão do commit **`632d1f7`** (26/11/2026).

A pasta `SQL/` do repositório do professor fica em [`../sql/`](../sql), porque é a base
deste projeto. Aqui estão os outros módulos do curso.

## Última atualização por pasta (mais recente primeiro)

**Data** = último commit do professor que alterou o conteúdo daquela pasta. Commits que
só criaram ou apagaram `txt.txt` de teste não contam — eles não mudam o material.
A mesma informação se repete no arquivo `ATUALIZADO_EM.txt` dentro de cada pasta, para
quem estiver olhando direto pelo Explorer.

| Atualizado em | Pasta | Commit | Conteúdo |
|---|---|---|---|
| **2026-11-26** | [`../sql/`](../sql) | `632d1f7` | Aulas de SQL, exercício e a **resolução do professor** (`exercicio_sql_resolvido.sql`) |
| **2026-11-25** | [`pipeline_de_dados_avançado/`](pipeline_de_dados_avançado) | `62f23db` | **Módulo novo:** ETL RAW → SILVER de viagens a serviço — `0_criar_banco.sql`, `1_extrair.py`, `2_transformar.py`, `banco.py`, `config.py`, `Requirements.txt` e diagrama |
| **2026-11-25** | [`conexao_postgresql/`](conexao_postgresql) | `9f104a7` | Scripts `01`…`05`, `config.py`, `aula_02.ipynb` e o **novo** `06_consulta_sqlachemy.ipynb` — a mesma aula de PostgreSQL deste projeto |
| 2026-11-02 | [`introcucao_classes/`](introcucao_classes) | `2035e65` | Notebook de introdução a classes (o nome com "introcucao" é do original) |
| 2026-10-29 | [`pipeline_de_dados_simples/`](pipeline_de_dados_simples) | `fdc8912` | `extract.py`, `transform.py`, `load.py`, `pipeline.py` e notebook com PIB |
| 2026-10-26 | [`web_scraping/`](web_scraping) | `1331d49` | Notebook com Selenium e planilha de citações |
| 2026-10-26 | [`api_TSE/`](api_TSE) | `0180346` | Notebook da API do TSE e planilhas de eleição (1º e 2º turno) |
| 2026-10-21 | [`modulo_pandas/`](modulo_pandas) | `d63f2ed` | Notebooks de introdução, limpeza, transformações e visualizações, com planilhas e painel |
| 2026-10-15 | [`modulo_numpy/`](modulo_numpy) | `53c0472` | Notebook de operações numéricas com NumPy |
| 2026-10-14 | [`exercicio_02/`](exercicio_02) | `2601dbe` | Notebook do exercício 2 com `produtos.csv`, `vendas.xlsx` e `fornecedores.xlsx` |
| 2026-10-09 | [`logica_programacao_modulos_iniciais_python/`](logica_programacao_modulos_iniciais_python) | `cae30d2` | Notebooks de lógica, regex, `datetime`, listas e manipulação básica |
| 2026-10-09 | [`funcoes_e_modularizacao/`](funcoes_e_modularizacao) | `7fad9da` | Notebook e módulos `.py` de funções (`calculos`, `conversor`, `tratamento`) |
| 2026-10-07 | [`exercicio_01/`](exercicio_01) | `02ef642` | Enunciado e resposta do exercício 1 em notebook |

**Tamanho:** 62 arquivos de material, cerca de 17,1 MB (as planilhas do TSE respondem
pela maior parte), mais os 12 marcadores `ATUALIZADO_EM.txt`.

## O que a conferência de 27/11/2026 encontrou

O professor mexeu no repositório entre 25 e 26/11/2026 e trouxe três novidades, todas
já copiadas para cá:

1. `SQL/exercicio_sql_resolvido.sql` — **a resolução dele** para as 7 questões do
   exercício (fica em [`../sql/`](../sql), ao lado da minha resposta).
2. `conexao_postgresql/06_consulta_sqlachemy.ipynb` — notebook que lê uma view do
   PostgreSQL com **SQLAlchemy + pandas** (`pd.read_sql_query`) em vez de `psycopg2`.
3. `pipeline_de_dados_avançado/` — módulo novo, com ETL em camadas:

   | Arquivo | Papel |
   |---|---|
   | `0_criar_banco.sql` | Cria as tabelas `raw_*` (tudo `VARCHAR`) e `silver_*` (tipos, FKs e `CHECK`) |
   | `1_extrair.py` | Baixa um `.zip` do Google Drive (`gdown`), abre cada CSV e carrega em blocos na camada RAW com `TRUNCATE` antes (rodar de novo não duplica) |
   | `2_transformar.py` | Copia RAW → SILVER convertendo data `DD/MM/YYYY`, valor `1.234,56` e calculando `valor_total` e `duracao_dias` |
   | `banco.py` | `conectar()`, `executar()` e `inserir_em_lote()` com mensagem de erro explicativa |
   | `config.py` | Lê o `.env` sozinho (sem `python-dotenv`), guarda `POSTGRES_CONFIG`, `ARQUIVOS`, `TAMANHO_BLOCO` |
   | `Requirements.txt` | `gdown`, `matplotlib`, `pandas`, `psycopg2-binary`, `SQLAlchemy` |

   **Falta o passo 3:** o professor apagou `3_analise.ipynb` do repositório (commit
   `cdcbfd9`), então o módulo termina na camada SILVER. Não há `3_analise.py` para
   copiar — está registrado como limitação, não como esquecimento meu.

## Divergências em relação ao original

1. `conexao_postgresql/config.py` tinha a senha do PostgreSQL escrita literalmente no
   arquivo. Como este projeto não versiona valor de segredo, a cópia lê a senha de
   `DB_SENHA` (`.env` ou variável de ambiente) — o resto do arquivo é igual.
2. `pipeline_de_dados_avançado/.env` **não foi copiado**: era o arquivo do professor com
   a senha dele. No lugar existe `.env.example`, com os mesmos nomes de variável
   (`POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_USER`, `POSTGRES_PASSWORD`,
   `POSTGRES_DATABASE`) e sem nenhum valor. O `.env` de verdade você cria copiando o
   modelo.
3. `ATUALIZADO_EM.txt` é arquivo meu, não do professor: existe em cada pasta para
   carregar a data da última atualização.
4. O `.gitignore` de `pipeline_de_dados_avançado/` foi copiado como está (ignora `.env`,
   `.zip`, `.csv`, `data/` e `__pycache__` dentro daquela pasta).

Os notebooks de lógica usam senhas fictícias em exercícios (ex.: `python123`); são
material didático, não credenciais.

## Como atualizar

```powershell
git clone https://github.com/clebsonsouza-ctrl/analise_dados_python_t7.git "$env:TEMP\prof_repo"
# 1) compare o que mudou (a data por pasta sai do próprio histórico)
cd "$env:TEMP\prof_repo"
git log -1 --date=short --format='%ad %h' -- <pasta> ':!*.txt'
# 2) copie as pastas desejadas de $env:TEMP\prof_repo para cá
# 3) atualize o ATUALIZADO_EM.txt da pasta, a tabela acima e o docs/FONTE_DO_MATERIAL.md
```

Registro da conferência e da origem: [`../docs/FONTE_DO_MATERIAL.md`](../docs/FONTE_DO_MATERIAL.md).
O repositório do professor não declara licença; o material está aqui apenas para estudo,
com crédito e link para a origem.
