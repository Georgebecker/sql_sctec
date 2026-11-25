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
| **Conferido em** | 25/11/2026 |

## Arquivos copiados (sem alteração)

A conferência foi feita comparando o hash do conteúdo local com o blob do GitHub
(`git hash-object --no-filters` × SHA do arquivo na API). Todos batem byte a byte:

| Arquivo local | Tamanho | SHA do blob |
|---|---:|---|
| `sql/comandos_essenciais.sql` | 5.249 B | `50f4507d6633d645707b6aab1319b9ad4dd293dc` |
| `sql/comandos_avançados.sql` | 10.278 B | `04ef3f83db522b761e949c2c77137d551e8182f0` |
| `sql/criar_atualizar_alterar_deletar.sql` | 14.619 B | `5561ef1c506a2273403566778c8083e65b297c85` |
| `sql/exercicio_sql.sql` | 6.273 B | `b183cc787a662e8ba028353ae870e2814e889454` |
| `sql/relacao_tabelas.png` | 23.453 B | `697b72a3aa1ea43234d8cc5dd3e169ae549d2537` |

## O que é meu, a partir dessa base

- `config.py`, `teste_conexao.py`, `criar_banco.py`, `criar_tabela.py`,
  `inserir_dados.py`, `verificar_dados.py` e `resolver_exercicios.py`.
- `sql/exercicio_sql_respostas.sql` — respostas das 7 questões do professor.
- Volume gerado na carga (60 clientes, 18 produtos, 200 vendas e status).
- `docs/`, `img/` e o `README.md` deste projeto.

## Última checagem de novidades (25/11/2026)

O professor atualizou o repositório em **24/11/2026** (commits `fc9b696` e `d4d60e1`),
adicionando à pasta `conexao_postgresql/`:

- `03_criar_tabela.py`
- `04_inserir_dados.py`
- `05_selecionar_dados.py`
- `aula_02.ipynb`

A pasta `SQL/` **não mudou** — os cinco arquivos continuam idênticos aos copiados.

Também existem no repositório do professor, e foram **copiados em 25/11/2026** para
[`material_professor/`](../material_professor) na versão do commit `d4d60e1`:
`api_TSE/`, `conexao_postgresql/`, `exercicio_01/`, `exercicio_02/`,
`funcoes_e_modularizacao/`, `introcucao_classes/`,
`logica_programacao_modulos_iniciais_python/`, `modulo_numpy/`, `modulo_pandas/`,
`pipeline_de_dados_simples/` e `web_scraping/`.

São 51 arquivos (~16,5 MB). Cinquenta são cópias exatas, conferidas por hash SHA-256;
`conexao_postgresql/config.py` é a única exceção: a senha literal que vinha no arquivo
foi trocada pela leitura de `DB_SENHA`, porque este projeto não versiona valor de
segredo. A divergência está anotada em
[`material_professor/LEIA-ME.md`](../material_professor/LEIA-ME.md).

O guia de cada pasta está em
[`material_professor/LEIA-ME.md`](../material_professor/LEIA-ME.md).

## Licença e uso

O repositório do professor **não declara licença**. Por isso o material dele fica aqui
apenas para estudo, com crédito e link para a origem, e sem alteração de conteúdo. Se
ele publicar uma licença, este arquivo deve ser atualizado.
