"""Mostra a view de vendas no pandas, usando SQLAlchemy para conectar.

Uso: python consulta_sqlalchemy.py            # mostra 10 linhas
     python consulta_sqlalchemy.py --limite 50

Por que este arquivo existe: em 25/11/2026 o professor publicou o notebook
``material_professor/conexao_postgresql/06_consulta_sqlachemy.ipynb``, que faz
exatamente isso dentro do Jupyter. Notebook é bom para rascunho, mas não roda no
terminal nem entra numa rotina — então escrevi a versão de linha de comando,
com os dados de conexão vindo do ``config.py`` deste projeto em vez de fixos no
código.

Outra saída que eu considerei: continuar com psycopg2, como o resto do projeto,
e montar a tabela na mão. Não escolhi porque o ponto do notebook é justamente
mostrar o caminho curto — conectar e pedir o resultado já em tabela.

Antes de rodar: a view ``vw_relatorio_vendas`` precisa existir. Quem cria é
``python resolver_exercicios.py -q 7``.
"""

import argparse

import pandas as pd
from sqlalchemy import URL, create_engine
from sqlalchemy.exc import SQLAlchemyError

import config

# Guardei o nome da view numa constante para não repetir texto solto no meio do
# código: se um dia o relatório mudar de nome, muda aqui e acabou.
VIEW = "vw_relatorio_vendas"

LIMITE_PADRAO = 10


def montar_url() -> URL:
    """Monta o endereço do banco no formato que o SQLAlchemy entende.

    Problema: quando a senha tem @, / ou :, o endereço montado à mão quebra, e o
    erro aparece longe da causa.
    Resolvi: usar ``URL.create``, que escapa cada pedaço por mim.
    Outra saída: montar o texto na mão — funcionou aqui, porque a minha senha não
    tem esses caracteres, mas quebraria na primeira senha com @.
    """
    return URL.create(
        drivername="postgresql+psycopg2",
        username=config.USUARIO,
        password=config.SENHA,
        host=config.SERVIDOR,
        port=config.PORTA,
        database=config.BANCO,
    )


def ler_view(limite: int) -> pd.DataFrame:
    """Devolve as ``limite`` vendas mais recentes da view, já como tabela do pandas.

    A engine é a central de conexões do SQLAlchemy: abre, reaproveita e fecha
    conexão sozinha. O ``engine.dispose()`` no fim evita deixar conexão pendurada
    no servidor — várias execuções sem isso acabam travando o banco.
    """
    engine = create_engine(
        montar_url(),
        connect_args={"connect_timeout": 5},
    )
    try:
        with engine.connect() as conexao:
            # O `limite` já chega como número (int) do argparse, então colar ele
            # direto no SQL é seguro: não é texto livre digitado por alguém.
            # Se um dia virar texto, tem que passar como parâmetro (params=).
            return pd.read_sql_query(
                f"SELECT * FROM {VIEW} "
                f"ORDER BY data_venda DESC, id_venda DESC LIMIT {limite}",
                conexao,
            )
    finally:
        engine.dispose()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Consulta a view de vendas com SQLAlchemy + pandas."
    )
    parser.add_argument(
        "--limite",
        type=int,
        default=LIMITE_PADRAO,
        help=f"quantas linhas mostrar (padrão: {LIMITE_PADRAO})",
    )
    argumentos = parser.parse_args()

    print(f"Banco: {config.BANCO} em {config.SERVIDOR}:{config.PORTA}")
    print(f"View:  {VIEW}\n")

    try:
        tabela = ler_view(argumentos.limite)
    except SQLAlchemyError as erro:
        # Em vez de mostrar o erro cru do driver, uso a tradução que já existe no
        # config.py: ela diz em português o que aconteceu e o que fazer agora.
        # Outra saída seria escrever um aviso novo aqui — mas aí eu ficaria com
        # duas versões do mesmo texto para manter.
        raise SystemExit(config.explicar_falha(erro, config.BANCO))

    if tabela.empty:
        print("A view existe, mas não devolveu nenhuma linha.")
        return

    print(tabela.to_string(index=False))
    print(f"\n{len(tabela)} linha(s) de {len(tabela.columns)} coluna(s).")


if __name__ == "__main__":
    main()
