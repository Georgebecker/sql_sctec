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

- Os scripts que eu escrevi: `config.py`, `teste_conexao.py`, `criar_banco.py`,
  `criar_tabela.py`, `inserir_dados.py`, `verificar_dados.py`,
  `resolver_exercicios.py` e `consulta_sqlalchemy.py` (este último saiu do notebook
  novo de SQLAlchemy dele).
- `sql/exercicio_sql_respostas.sql` — as minhas respostas das 7 questões.
- O volume que a carga gera (60 clientes, 18 produtos, 200 vendas e status).
- `docs/`, `img/` e o `README.md`.

## Última checagem de novidades (27/11/2026)

O que eu fiz: clonei o repositório dele de novo e comparei arquivo por arquivo pelo
hash. Não confiei em nome nem em tamanho — tentar pelo tamanho me enganaria, porque um
notebook regravado muda de tamanho sem mudar de conteúdo útil.

O que achei: quatro novidades, todas já copiadas.

| Novidade | Onde ficou aqui | Commit da origem |
|---|---|---|
| `SQL/exercicio_sql_resolvido.sql` — a resolução **dele** para as 7 questões | [`sql/exercicio_sql_resolvido.sql`](../sql/exercicio_sql_resolvido.sql) | `632d1f7` |
| `conexao_postgresql/06_consulta_sqlachemy.ipynb` — lê uma view com SQLAlchemy + pandas | [`material_professor/conexao_postgresql/`](../material_professor/conexao_postgresql) | `9f104a7` |
| `pipeline_de_dados_avançado/` — módulo novo de ETL RAW → SILVER | [`material_professor/pipeline_de_dados_avançado/`](../material_professor/pipeline_de_dados_avançado) | `62f23db` |
| `pipeline_de_dados_avançado/3_analise.ipynb` — o passo 3 que faltava (consultas e gráficos sobre a camada SILVER) | [`material_professor/pipeline_de_dados_avançado/3_analise.ipynb`](../material_professor/pipeline_de_dados_avançado/3_analise.ipynb) | `509afdc` |

Ele subiu o `3_analise.ipynb`, apagou e publicou de novo em 28/11/2026 — por isso apareceu
duas vezes na minha conferência.

Outra saída que eu considerei: copiar as pastas inteiras por cima das que já estavam
aqui. Funcionaria, mas eu perderia a resposta para "o que ele mudou desta vez" e o
commit ficaria gigante sem precisar — foi justamente o que aconteceu na primeira vez que
trouxe esse material.

Os hashes dos arquivos novos, para quem quiser repetir a conferência:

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
| `material_professor/pipeline_de_dados_avançado/3_analise.ipynb` | 242.460 B | `83db8a728971ad5018c7cbd12011e4ebc8e695d6` |

Um arquivo da origem ficou de fora, e foi de propósito:

- `pipeline_de_dados_avançado/.env` — tinha a senha do banco dele. No lugar coloquei
  `.env.example`, com os mesmos nomes de variável e nenhum valor. Como resolvi: copiei o
  arquivo modelo e apaguei os valores. Outra saída seria copiar o `.env` e trocar a
  senha dentro; não quis, porque o histórico do git guarda tudo que já entrou, e senha
  no histórico fica lá para sempre.

O resto não mudou: os 50 arquivos copiados em 25/11 continuam com hash idêntico ao da
origem.

Antes disso, em 24/11/2026 (commits `fc9b696` e `d4d60e1`), ele tinha adicionado
`03_criar_tabela.py`, `04_inserir_dados.py`, `05_selecionar_dados.py` e `aula_02.ipynb`
em `conexao_postgresql/` — esses já vieram na cópia daquela data.

### Material em `material_professor/` (versão `509afdc`)

Estão lá as 12 pastas do curso: `api_TSE/`, `conexao_postgresql/`, `exercicio_01/`,
`exercicio_02/`, `funcoes_e_modularizacao/`, `introcucao_classes/`,
`logica_programacao_modulos_iniciais_python/`, `modulo_numpy/`, `modulo_pandas/`,
`pipeline_de_dados_avançado/`, `pipeline_de_dados_simples/` e `web_scraping/`.

Conta fechada: 63 arquivos de material (uns 17,3 MB — as planilhas do TSE pesam mais) e
12 marcadores `ATUALIZADO_EM.txt`, um por pasta. Desses 63, 61 são cópia exata conferida
por hash; as exceções são o `config.py` do `conexao_postgresql` (a senha saiu do arquivo)
e o `.env`, que virou `.env.example`. O porquê de cada uma está em
[`material_professor/LEIA-ME.md`](../material_professor/LEIA-ME.md), junto com a tabela
de datas — a pasta mais recente é a `pipeline_de_dados_avançado/` (28/11/2026).

## Licença e uso

**Deste projeto:** só aluno do curso SCTEC pode usar — ver [`../LICENSE`](../LICENSE).
Não é open source: ninguém pode vender nem repassar para quem não é do curso.

**Do professor:** o repositório dele **não declara licença nenhuma**. Por isso o material
dele fica aqui só como apoio de estudo, com crédito e link para a origem, e não entra na
licença deste projeto. Se um dia ele publicar uma licença, este arquivo precisa ser
atualizado.
