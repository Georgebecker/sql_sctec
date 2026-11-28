# Fonte do material — professor Clebson Souza

Este projeto usa, como base de estudo, os arquivos de aula do professor
**Clebson Souza**:

| | |
|---|---|
| **Professor** | Clebson Souza |
| **GitHub** | <https://github.com/clebsonsouza-ctrl> |
| **Repositório** | <https://github.com/clebsonsouza-ctrl/analise_dados_python_t7> |
| **Curso** | Análise de Dados com Python — Turma 7 (descrição do repositório) |
| **Pasta usada** | [`SQL/`](https://github.com/clebsonsouza-ctrl/analise_dados_python_t7/tree/main/SQL) |
| **Conferido em** | 27/11/2026 |

## Arquivos copiados (sem alteração)

A conferência foi feita comparando o hash do conteúdo local com o blob do GitHub
(`git hash-object --no-filters` × SHA do arquivo na API). Todos batem byte a byte:

| Arquivo local | Tamanho | SHA do blob |
|---|---:|---|
| `sql/comandos_essenciais.sql` | 5.249 B | `50f4507d6633d645707b6aab1319b9ad4dd293dc` |
| `sql/comandos_avançados.sql` | 10.278 B | `04ef3f83db522b761e949c2c77137d551e8182f0` |
| `sql/criar_atualizar_alterar_deletar.sql` | 14.619 B | `5561ef1c506a2273403566778c8083e65b297c85` |
| `sql/exercicio_sql.sql` | 6.273 B | `b183cc787a662e8ba028353ae870e2814e889454` |
| `sql/exercicio_sql_resolvido.sql` | 12.898 B | `2bc75095b1e00bbe7ea9cf6943cec9df516c216b` |
| `sql/relacao_tabelas.png` | 23.453 B | `697b72a3aa1ea43234d8cc5dd3e169ae549d2537` |

## O que é meu, a partir dessa base

- `config.py`, `teste_conexao.py`, `criar_banco.py`, `criar_tabela.py`,
  `inserir_dados.py`, `verificar_dados.py`, `resolver_exercicios.py` e
  `consulta_sqlalchemy.py` (este último inspirado no notebook novo de SQLAlchemy).
- `sql/exercicio_sql_respostas.sql` — respostas das 7 questões do professor.
- Volume gerado na carga (60 clientes, 18 produtos, 200 vendas e status).
- `docs/`, `img/` e o `README.md` deste projeto.

## Última checagem de novidades (27/11/2026)

O professor mexeu no repositório em **25 e 26/11/2026** e trouxe três novidades, todas
já copiadas:

| Novidade | Onde ficou aqui | Commit da origem |
|---|---|---|
| `SQL/exercicio_sql_resolvido.sql` — a resolução **dele** para as 7 questões | [`sql/exercicio_sql_resolvido.sql`](../sql/exercicio_sql_resolvido.sql) | `632d1f7` |
| `conexao_postgresql/06_consulta_sqlachemy.ipynb` — lê uma view com SQLAlchemy + pandas | [`material_professor/conexao_postgresql/`](../material_professor/conexao_postgresql) | `9f104a7` |
| `pipeline_de_dados_avançado/` — módulo novo de ETL RAW → SILVER | [`material_professor/pipeline_de_dados_avançado/`](../material_professor/pipeline_de_dados_avançado) | `62f23db` |

Hashes dos arquivos novos (blob do git, `git hash-object --no-filters`, conferidos
contra o clone da origem):

| Arquivo local | Tamanho | SHA do blob |
|---|---:|---|
| `sql/exercicio_sql_resolvido.sql` | 12.898 B | `2bc75095b1e00bbe7ea9cf6943cec9df516c216b` |
| `material_professor/conexao_postgresql/06_consulta_sqlachemy.ipynb` | 18.950 B | `2f4cff4bbd495807a9833956276613681cbb6b95` |
| `material_professor/pipeline_de_dados_avançado/0_criar_banco.sql` | 12.880 B | `df610bc2baec2d49a890686bc5ca0e8a534b3fda` |
| `material_professor/pipeline_de_dados_avançado/1_extrair.py` | 5.205 B | `b50e4541c03b94e902b5f782ffd7d02b276ba739` |
| `material_professor/pipeline_de_dados_avançado/2_transformar.py` | 5.730 B | `07e02bfbe59b2ddba29a4797b945bec3526f61f9` |
| `material_professor/pipeline_de_dados_avançado/banco.py` | 1.817 B | `aa5859db0e754f8fafb14473b360b6ef1f887c10` |
| `material_professor/pipeline_de_dados_avançado/config.py` | 3.092 B | `15c36952394fd1a74ca2e364b7b4591231471875` |
| `material_professor/pipeline_de_dados_avançado/Requirements.txt` | 92 B | `c6b12a8b3b3fe596ff70aaad80546c2d4f094349` |
| `material_professor/pipeline_de_dados_avançado/relacao_tabelas.png` | 629.494 B | `d3383699ecfcd5c5e7eb9cca5eec26b35575ca70` |
| `material_professor/pipeline_de_dados_avançado/.gitignore` | 62 B | `97cb8b2d05d7ac0200d6329bf8e65bd5c0d89795` |

Dois arquivos da origem **não** foram trazidos, de propósito:

- `pipeline_de_dados_avançado/.env` — continha a senha do banco dele. No lugar existe
  `.env.example`, com os mesmos nomes de variável e nenhum valor.
- `pipeline_de_dados_avançado/3_analise.ipynb` — o professor **apagou** esse arquivo
  (commit `cdcbfd9`) antes de publicar o módulo. O módulo termina na camada SILVER.

Nada mais mudou: os 50 arquivos copiados em 25/11 continuam com hash idêntico ao da
origem.

Antes disso, em 24/11/2026 (commits `fc9b696` e `d4d60e1`), ele havia adicionado
`03_criar_tabela.py`, `04_inserir_dados.py`, `05_selecionar_dados.py` e `aula_02.ipynb`
em `conexao_postgresql/` — já copiados naquela data.

### Material em `material_professor/` (versão `632d1f7`)

Foram copiados para [`material_professor/`](../material_professor):
`api_TSE/`, `conexao_postgresql/`, `exercicio_01/`, `exercicio_02/`,
`funcoes_e_modularizacao/`, `introcucao_classes/`,
`logica_programacao_modulos_iniciais_python/`, `modulo_numpy/`, `modulo_pandas/`,
`pipeline_de_dados_avançado/`, `pipeline_de_dados_simples/` e `web_scraping/`.

São 62 arquivos de material, cerca de 17,1 MB — mais os 12 marcadores
`ATUALIZADO_EM.txt`, um por pasta. Sessenta são cópias exatas, conferidas por hash;
as exceções são `conexao_postgresql/config.py` (a senha literal foi trocada pela
leitura de `DB_SENHA`), o `.env` (substituído por `.env.example`) e os marcadores de
data. As divergências estão anotadas em
[`material_professor/LEIA-ME.md`](../material_professor/LEIA-ME.md), que também traz a
**tabela por data** — a pasta mais recente é a `SQL/` (26/11/2026).

## Licença e uso

**Deste projeto:** uso restrito aos alunos do curso SCTEC — ver [`../LICENSE`](../LICENSE).
Não é open source: proíbe fim comercial e redistribuição para quem não é aluno do curso.

**Do professor:** o repositório dele **não declara licença**. Por isso o material fica
aqui apenas como apoio de estudo do curso, com crédito e link para a origem, e não é
coberto pela licença deste projeto. Se ele publicar uma licença, este arquivo deve ser
atualizado.
