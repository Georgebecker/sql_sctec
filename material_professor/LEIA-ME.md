# Material do professor Clebson Souza

Cópia fiel das pastas do curso que ficam em
[`clebsonsouza-ctrl/analise_dados_python_t7`](https://github.com/clebsonsouza-ctrl/analise_dados_python_t7),
na versão do commit **`632d1f7`** (26/11/2026).

A pasta `SQL/` do repositório do professor fica em [`../sql/`](../sql), porque é a base
deste projeto. Aqui estão os outros módulos do curso.

## Última atualização por pasta (mais recente primeiro)

Coloquei a data em cada pasta por um motivo prático: queria saber, sem abrir arquivo
nenhum, qual parte do curso o professor mexeu por último.

Como cheguei nessa data: rodei `git log` no repositório dele, pasta por pasta, e peguei
o último commit que mudou algo de verdade. Na primeira tentativa a conta saiu errada —
em algumas pastas o "último commit" era só um `txt.txt` de teste que ele criou e apagou,
e isso dava data nova para material que ele nem tocou. Passei a ignorar esses arquivos
(`':!*.txt'`) e a data ficou honesta. Outra saída seria usar a data do clone; deixei de
lado porque mostraria quando eu copiei, não quando ele mudou.

A mesma data está escrita no `ATUALIZADO_EM.txt` dentro de cada pasta, para quem olha
pelo Explorer e não abre este LEIA-ME.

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

Fui conferir se ele tinha mexido em algo desde a última cópia. Comparei arquivo por
arquivo pelo hash (não pelo nome nem pelo tamanho) e achei três novidades, todas já
copiadas para cá:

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

   **A pasta está sem o passo 3:** ele chegou a subir um `3_analise.ipynb` e depois
   apagou (commit `cdcbfd9`). Então o módulo dele termina na camada SILVER e não existe
   arquivo de análise para eu copiar — deixei registrado como limitação, não é
   esquecimento meu. Se ele publicar de novo, é só copiar e atualizar a data.

## O que mudei na cópia (e por quê)

1. `conexao_postgresql/config.py` veio com a senha do banco escrita no próprio arquivo.
   Aqui não guardo senha em arquivo versionado, então troquei aquela linha pela leitura
   de `DB_SENHA`. No resto do arquivo não mexi — é essa linha que faz ele não bater byte
   a byte com o original.
   Outra saída: deixar como veio e simplesmente não rodar aquele config. Não quis,
   porque senha que entra no GitHub fica no histórico para sempre.
2. `pipeline_de_dados_avançado/.env` eu **não copiei**: era o arquivo dele, com a senha
   dele. No lugar coloquei `.env.example`, com os mesmos cinco nomes de variável
   (`POSTGRES_HOST`, `POSTGRES_PORT`, `POSTGRES_USER`, `POSTGRES_PASSWORD`,
   `POSTGRES_DATABASE`) e nenhum valor. Para usar, copie o modelo para `.env` e preencha
   com os seus dados.
3. `ATUALIZADO_EM.txt` é meu, não dele. Existe em cada pasta só para guardar a data.
4. O `.gitignore` de `pipeline_de_dados_avançado/` é dele e foi copiado como estava:
   ignora `.env`, `.zip`, `.csv`, `data/` e `__pycache__` dentro daquela pasta.

Os notebooks de lógica têm senhas inventadas nos exercícios (tipo `python123`). É
material de aula, não credencial de ninguém.

## Como atualizar na próxima vez

O roteiro que funcionou aqui:

```powershell
git clone https://github.com/clebsonsouza-ctrl/analise_dados_python_t7.git "$env:TEMP\prof_repo"

# 1) a data de cada pasta sai do histórico dele, ignorando os txt de teste
cd "$env:TEMP\prof_repo"
git log -1 --date=short --format='%ad %h' -- <pasta> ':!*.txt'

# 2) compare o que mudou antes de copiar: hash, não só nome nem tamanho
Get-ChildItem -Recurse -File | Get-FileHash

# 3) copie só o que mudou e atualize: ATUALIZADO_EM.txt da pasta, a tabela acima
#    e o docs/FONTE_DO_MATERIAL.md
```

Se der preguiça de comparar hash, copiar a pasta inteira também funciona — só se perde a
informação de "o que mudou desta vez", e o commit fica grande sem precisar.

Registro da conferência e da origem: [`../docs/FONTE_DO_MATERIAL.md`](../docs/FONTE_DO_MATERIAL.md).
O repositório do professor não declara licença; o material está aqui apenas para estudo,
com crédito e link para a origem.
