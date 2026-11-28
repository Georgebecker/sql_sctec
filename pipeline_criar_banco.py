"""Cria as tabelas do pipeline avançado: camada RAW e camada SILVER.

Uso: python pipeline_criar_banco.py

Problema: o módulo novo do professor (material_professor/pipeline_de_dados_avançado)
tem o desenho das tabelas dentro de um .sql, e eu não queria copiar esse desenho para
o meu código — duas cópias viram duas verdades, e um dia uma fica diferente da outra.

Resolvi: este script lê o .sql dele e executa no banco deste projeto. O desenho fica
num lugar só.

Outra saída: reescrever o CREATE TABLE aqui dentro. Funcionaria hoje, mas se ele mudar
uma coluna no .sql dele eu não ficaria sabendo.

Ordem de execução (importa, por causa das chaves estrangeiras):
    python pipeline_criar_banco.py     # cria o banco (se faltar) + tabelas raw_* e silver_*
    python pipeline_extrair.py         # CSV -> raw_*
    python pipeline_transformar.py     # raw_* -> silver_*
    python pipeline_analisar.py        # perguntas de negócio e gráficos

O banco é separado do banco de vendas (DB_NOME): aqui o padrão é `sctec_pipeline`,
definido em DB_NOME_PIPELINE no .env. Usuário e senha são os mesmos do projeto.
"""

from pathlib import Path

from psycopg2 import sql

import config

# O .sql é do professor, copiado sem alteração para material_professor/.
ARQUIVO_SQL = (
    Path(__file__).resolve().parent
    / "material_professor"
    / "pipeline_de_dados_avançado"
    / "0_criar_banco.sql"
)


def banco_existe(conexao, nome: str) -> bool:
    """Diz se já existe um banco com esse nome no servidor."""
    with conexao.cursor() as cursor:
        cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (nome,))
        return cursor.fetchone() is not None


def garantir_banco() -> None:
    """Cria o banco do pipeline se ele ainda não existir.

    Problema: o PostgreSQL não tem "CREATE DATABASE IF NOT EXISTS", e as tabelas não
    podem nascer sem o banco.
    Resolvi: perguntar a lista de bancos do servidor (pg_database) e só criar quando
    falta — igual ao criar_banco.py. Usa o mesmo usuário e senha do projeto; só o nome
    do banco é diferente.
    Outra saída: pedir para o usuário criar na mão. Funciona, mas quebra a sequência de
    comandos do pipeline em um passo manual.
    """
    conexao = config.conectar(banco="postgres")
    # CREATE DATABASE não roda dentro de transação; autocommit resolve.
    conexao.autocommit = True
    try:
        if banco_existe(conexao, config.BANCO_PIPELINE):
            print(f"Banco '{config.BANCO_PIPELINE}' já existe.")
            return
        with conexao.cursor() as cursor:
            cursor.execute(
                sql.SQL("CREATE DATABASE {}").format(
                    sql.Identifier(config.BANCO_PIPELINE)
                )
            )
        print(f"Banco '{config.BANCO_PIPELINE}' criado.")
    finally:
        conexao.close()


def main() -> None:
    if not ARQUIVO_SQL.exists():
        raise SystemExit(
            f"Não achei o arquivo {ARQUIVO_SQL}.\n"
            "Ele faz parte do material do professor; veja material_professor/LEIA-ME.md."
        )

    garantir_banco()

    sql_texto = ARQUIVO_SQL.read_text(encoding="utf-8")

    conexao = config.conectar(config.BANCO_PIPELINE)
    try:
        with conexao:
            with conexao.cursor() as cursor:
                # psycopg2 aceita o arquivo inteiro de uma vez: ele envia os comandos
                # em sequência e para no primeiro erro. Por isso `with conexao:` é
                # importante aqui — se algo falhar no meio, o banco volta ao que era.
                cursor.execute(sql_texto)
                cursor.execute(
                    "SELECT tablename FROM pg_tables "
                    "WHERE schemaname = 'public' ORDER BY tablename"
                )
                tabelas = [linha[0] for linha in cursor.fetchall()]
    finally:
        conexao.close()

    print(f"Banco: {config.BANCO_PIPELINE} em {config.SERVIDOR}:{config.PORTA}")
    print("Tabelas no banco:", ", ".join(tabelas))
    print("Próximo passo: python pipeline_extrair.py")


if __name__ == "__main__":
    main()
