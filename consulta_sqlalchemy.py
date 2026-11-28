"""Leva a view de vendas do PostgreSQL para uma tabela do pandas usando SQLAlchemy.

Uso: python consulta_sqlalchemy.py            # mostra 10 linhas
     python consulta_sqlalchemy.py --limite 50

Por que existe: a partir de 25/11/2026 o professor passou a mostrar, no notebook
``material_professor/conexao_postgresql/06_consulta_sqlachemy.ipynb``, um jeito
mais curto de trazer o resultado do banco para o pandas: uma "engine" do
SQLAlchemy e uma linha de ``pd.read_sql_query``. Este script faz o mesmo contra o
banco deste projeto, sem precisar abrir notebook.

Analogia: com o psycopg2 você vai ao balcão e recebe item por item, montando a
tabela na mão. Com o SQLAlchemy existe um atendente que já sabe onde fica cada
gaveta; o pandas recebe a bandeja pronta, com nome de coluna e tipo.

Pré-requisito: a view ``vw_relatorio_vendas`` precisa existir — quem a cria é
``resolver_exercicios.py -q 7`` (ou a resposta 7 em ``sql/exercicio_sql_respostas.sql``).
"""

import argparse

import pandas as pd
from sqlalchemy import URL, create_engine
from sqlalchemy.exc import SQLAlchemyError

import config

# Nome da view em vez de uma consulta solta: se a regra do relatório mudar,
# muda num lugar só (a view) e este script continua igual.
VIEW = "vw_relatorio_vendas"

LIMITE_PADRAO = 10


def montar_url() -> URL:
    """Monta o endereço de conexão no formato que o SQLAlchemy entende.

    Por que não colar tudo numa string: ``URL.create`` cuida de escapar senha
    com caractere especial (``@``, ``/``, ``:``) — numa string montada à mão,
    esses caracteres quebram o endereço e o erro aparece longe da causa.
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
    """Devolve as ``limite`` vendas mais recentes da view, já como DataFrame.

    A engine é a "central de conexões" do SQLAlchemy: ela reaproveita conexões e
    traduz o SQL para o driver. ``engine.dispose()`` fecha tudo no fim — sem
    isso, cada execução deixaria uma conexão pendurada no servidor.
    """
    engine = create_engine(
        montar_url(),
        connect_args={"connect_timeout": 5},
    )
    try:
        with engine.connect() as conexao:
            # `limite` já é int (vem do argparse): interpolar aqui não abre
            # espaço para injeção de SQL, porque não é texto de usuário.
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
        # Reaproveita a tradução de erro do config.py: a mensagem sai em
        # português dizendo o que aconteceu e o que fazer, sem stack trace.
        raise SystemExit(config.explicar_falha(erro, config.BANCO))

    if tabela.empty:
        print("A view existe, mas não devolveu nenhuma linha.")
        return

    print(tabela.to_string(index=False))
    print(f"\n{len(tabela)} linha(s) de {len(tabela.columns)} coluna(s).")


if __name__ == "__main__":
    main()
