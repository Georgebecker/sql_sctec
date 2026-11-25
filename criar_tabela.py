"""Cria as quatro tabelas da aula, do jeito que o professor Clebson Souza desenhou.

Fonte: sql/criar_atualizar_alterar_deletar.sql (seção "CRIAÇÃO DE TABELAS").
O diagrama das relações está em sql/relacao_tabelas.png:

    clientes 1---N vendas N---1 produtos
    vendas   1---N status_vendas

A ordem de criação importa: uma tabela só pode apontar (FOREIGN KEY) para outra
que já existe — por isso clientes e produtos são criadas antes de vendas, e
vendas antes de status_vendas. É como construir um prédio: o andar de cima só
existe depois das colunas de baixo.

Uso: python criar_tabela.py   (pode rodar quantas vezes quiser: usa IF NOT EXISTS)
"""

import config

CRIAR_CLIENTES = """
CREATE TABLE IF NOT EXISTS clientes (
    id            SERIAL PRIMARY KEY,
    cliente       VARCHAR(100) NOT NULL,
    email         VARCHAR(255) NOT NULL,
    cidade        VARCHAR(100),
    estado        CHAR(2),
    idade         INTEGER,
    observacoes   TEXT,
    data_cadastro DATE,
    CONSTRAINT uq_clientes_email UNIQUE (email)
)
"""

CRIAR_PRODUTOS = """
CREATE TABLE IF NOT EXISTS produtos (
    id      SERIAL PRIMARY KEY,
    produto VARCHAR(100) NOT NULL,
    preco   NUMERIC(10,2) NOT NULL
)
"""

CRIAR_VENDAS = """
CREATE TABLE IF NOT EXISTS vendas (
    id                SERIAL PRIMARY KEY,
    data_venda        DATE,
    hora_venda        TIME,
    data_hora_registro TIMESTAMP,
    cliente_id        INTEGER NOT NULL,
    produto_id        INTEGER NOT NULL,
    quantidade        INTEGER,
    valor_total       NUMERIC(10,2),
    CONSTRAINT fk_vendas_clientes FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    CONSTRAINT fk_vendas_produtos FOREIGN KEY (produto_id) REFERENCES produtos(id),
    CONSTRAINT ck_vendas_valor CHECK (valor_total >= 0)
)
"""

CRIAR_STATUS_VENDAS = """
CREATE TABLE IF NOT EXISTS status_vendas (
    id          SERIAL PRIMARY KEY,
    venda_id    INTEGER NOT NULL,
    data_status DATE,
    status      VARCHAR(20),
    CONSTRAINT fk_status_vendas FOREIGN KEY (venda_id) REFERENCES vendas(id)
)
"""

# A ordem desta lista é a ordem de execução, do "andar de baixo" para cima.
TABELAS = [
    ("clientes", CRIAR_CLIENTES),
    ("produtos", CRIAR_PRODUTOS),
    ("vendas", CRIAR_VENDAS),
    ("status_vendas", CRIAR_STATUS_VENDAS),
]


def main() -> None:
    conexao = config.conectar()
    try:
        # `with conexao:` confirma (commit) no fim e desfaz tudo se um erro estourar:
        # ou as quatro tabelas nascem, ou nenhuma fica pela metade.
        with conexao:
            with conexao.cursor() as cursor:
                for nome, comando in TABELAS:
                    cursor.execute(comando)
                    print(f"tabela '{nome}': pronta")

        with conexao.cursor() as cursor:
            cursor.execute(
                "SELECT tablename FROM pg_tables "
                "WHERE schemaname = 'public' ORDER BY tablename"
            )
            existentes = [linha[0] for linha in cursor.fetchall()]
        print("Tabelas no banco:", ", ".join(existentes))
        print("Próximo passo: python inserir_dados.py")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
