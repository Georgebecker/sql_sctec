# Material do professor Clebson Souza

Cópia fiel das pastas do curso que ficam em
[`clebsonsouza-ctrl/analise_dados_python_t7`](https://github.com/clebsonsouza-ctrl/analise_dados_python_t7),
na versão do commit **`d4d60e1`** (24/11/2026). Nenhum arquivo foi alterado.

A pasta `SQL/` do repositório do professor fica em [`../sql/`](../sql), porque é a base
deste projeto. Aqui estão os outros módulos do curso.

| Pasta | Conteúdo |
|---|---|
| `api_TSE/` | Notebook da API do TSE e planilhas de eleição (1º e 2º turno) |
| `conexao_postgresql/` | Scripts `01_teste_conexao.py` … `05_selecionar_dados.py`, `config.py` e `aula_02.ipynb` — a mesma aula de PostgreSQL deste projeto |
| `exercicio_01/` | Enunciado e resposta do exercício 1 em notebook |
| `exercicio_02/` | Notebook do exercício 2 com `produtos.csv`, `vendas.xlsx` e `fornecedores.xlsx` |
| `funcoes_e_modularizacao/` | Notebook e módulos `.py` de funções (`calculos`, `conversor`, `tratamento`) |
| `introcucao_classes/` | Notebook de introdução a classes (o nome com "introcucao" é do original) |
| `logica_programacao_modulos_iniciais_python/` | Notebooks de lógica, regex, `datetime`, listas e manipulação básica |
| `modulo_numpy/` | Notebook de operações numéricas com NumPy |
| `modulo_pandas/` | Notebooks de introdução, limpeza, transformações e visualizações, com planilhas e painel |
| `pipeline_de_dados_simples/` | `extract.py`, `transform.py`, `load.py`, `pipeline.py` e notebook com PIB |
| `web_scraping/` | Notebook com Selenium e planilha de citações |

**Tamanho:** 51 arquivos, cerca de 16,5 MB (as planilhas do TSE respondem pela maior
parte).

## Divergência única em relação ao original

`conexao_postgresql/config.py` tinha a senha do PostgreSQL escrita literalmente no
arquivo. Como este projeto não versiona valor de segredo, a cópia lê a senha de
`DB_SENHA` (`.env` ou variável de ambiente) — o resto do arquivo é igual.
Os notebooks de lógica usam senhas fictícias em exercícios (ex.: `python123`); são
material didático, não credenciais.

## Como atualizar

```powershell
git clone --depth 1 https://github.com/clebsonsouza-ctrl/analise_dados_python_t7.git "$env:TEMP\prof_repo"
# copie as pastas desejadas de $env:TEMP\prof_repo para cá e confira os arquivos
```

Registro da conferência e da origem: [`../docs/FONTE_DO_MATERIAL.md`](../docs/FONTE_DO_MATERIAL.md).
O repositório do professor não declara licença; o material está aqui apenas para estudo,
com crédito e link para a origem.
