"""Cria o banco de estudos no PostgreSQL, se ele ainda não existir.

Por que existe: o PostgreSQL não aceita "CREATE DATABASE IF NOT EXISTS". Então o
script faz o que uma secretaria faria — confere a lista de bancos do servidor
(tabela ``pg_database``) e só cria quando o nome ainda não está lá. Rodar duas
vezes é seguro.

Uso: python criar_banco.py
"""

from psycopg2 import sql

import config


def banco_existe(conexao, nome: str) -> bool:
    """Diz se já existe um banco com esse nome no servidor."""
    with conexao.cursor() as cursor:
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (nome,))
        return cursor.fetchone() is not None


def main() -> None:
    conexao = config.conectar(banco="postgres")
    # CREATE DATABASE não pode rodar dentro de uma transação; autocommit desliga
    # a transação automática do driver ("cada comando vale na hora").
    conexao.autocommit = True
    try:
        if banco_existe(conexao, config.BANCO):
            print(f"O banco '{config.BANCO}' já existe. Nada a fazer.")
            return

        with conexao.cursor() as cursor:
            # `Identifier` coloca as aspas no nome com segurança (evita injeção de SQL).
            cursor.execute(
                sql.SQL("CREATE DATABASE {}").format(sql.Identifier(config.BANCO))
            )
        print(f"Banco '{config.BANCO}' criado. Próximo passo: python criar_tabela.py")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
