"""Responde uma única pergunta: o Python consegue conversar com o PostgreSQL?

Uso: python teste_conexao.py

O que ele confere, em ordem:
1. se o servidor aceita a senha configurada (no .env ou na variável do Windows);
2. qual é a versão do PostgreSQL;
3. se o banco do projeto já foi criado.

Ele não altera nada: só pergunta ao servidor e imprime a resposta.
"""

import config


def main() -> None:
    print(f"Servidor {config.SERVIDOR}:{config.PORTA} | usuário {config.USUARIO}")

    # O banco `postgres` é o "saguão de entrada": existe em toda instalação e serve
    # para testar a senha mesmo antes de o banco do projeto ser criado.
    conexao = config.conectar(banco="postgres")
    try:
        with conexao.cursor() as cursor:
            cursor.execute("SELECT version(), current_user")
            versao, usuario = cursor.fetchone()
            cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (config.BANCO,))
            banco_existe = cursor.fetchone() is not None
    finally:
        # `with conexao:` fecharia só a transação; fechar a conexão é close().
        conexao.close()

    print("Conexão OK.")
    print("  versão: ", versao.split(",")[0])
    print("  usuário:", usuario)
    if banco_existe:
        print(f"  banco '{config.BANCO}': existe — próximo passo: python criar_tabela.py")
    else:
        print(f"  banco '{config.BANCO}': ainda não existe — rode python criar_banco.py")


if __name__ == "__main__":
    main()
