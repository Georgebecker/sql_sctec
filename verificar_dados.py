"""Confere, de forma visível, o que já está dentro do banco de estudos.

Uso: python verificar_dados.py

Por que existe: depois de criar as tabelas e inserir os dados, é preciso uma
prova de que tudo entrou certo. Este script faz o papel de um "auditor": não
altera nada, só conta as linhas de cada tabela e mostra duas consultas de
exemplo com JOIN — a mesma ideia do diagrama sql/relacao_tabelas.png.

Analogia: as tabelas são quatro gavetas de arquivo. Contar as linhas é abrir
cada gaveta e ver quantas fichas há lá dentro; o JOIN é juntar a ficha do
cliente com a ficha da venda para descobrir quem comprou o quê.
"""

import config

# Cada item é (título legível, comando SQL). A ordem é a de leitura da tela.
CONSULTAS = [
    (
        "Top 5 clientes por valor comprado",
        """
        SELECT c.cliente,
               COUNT(*)               AS compras,
               SUM(v.valor_total)     AS total_gasto
        FROM vendas v
        JOIN clientes c ON c.id = v.cliente_id
        GROUP BY c.cliente
        ORDER BY total_gasto DESC
        LIMIT 5
        """,
    ),
    (
        "Situação atual de cada venda (últimas 5)",
        """
        -- DISTINCT ON guarda só a linha mais recente de cada venda; sem ele, uma
        -- venda com quatro status apareceria quatro vezes e o título mentiria.
        SELECT DISTINCT ON (v.id)
               v.id,
               c.cliente,
               p.produto,
               v.valor_total,
               s.status
        FROM vendas v
        JOIN clientes      c ON c.id = v.cliente_id
        JOIN produtos      p ON p.id = v.produto_id
        LEFT JOIN status_vendas s ON s.venda_id = v.id
        ORDER BY v.id DESC, s.data_status DESC NULLS LAST, s.id DESC
        LIMIT 5
        """,
    ),
    (
        "Resumo por status atual (quantas vendas e quanto valem)",
        """
        WITH ultimo_status AS (
            SELECT DISTINCT ON (venda_id) venda_id, status
            FROM status_vendas
            ORDER BY venda_id, data_status DESC NULLS LAST, id DESC
        )
        SELECT COALESCE(u.status, 'SEM STATUS') AS situacao,
               COUNT(*)                        AS vendas,
               SUM(v.valor_total)              AS total
        FROM vendas v
        LEFT JOIN ultimo_status u ON u.venda_id = v.id
        GROUP BY COALESCE(u.status, 'SEM STATUS')
        ORDER BY total DESC NULLS LAST
        """,
    ),
]


def imprimir_tabela(cursor) -> None:
    """Imprime o resultado da última consulta no formato de tabela simples.

    `cursor.description` traz o nome de cada coluna; `fetchall()` traz as linhas.
    Larguras calculadas pelo maior texto de cada coluna deixam tudo alinhado,
    como uma planilha no terminal.
    """
    colunas = [descricao[0] for descricao in cursor.description]
    linhas = cursor.fetchall()

    larguras = [len(nome) for nome in colunas]
    for linha in linhas:
        for indice, valor in enumerate(linha):
            larguras[indice] = max(larguras[indice], len(str(valor)))

    cabecalho = "  ".join(nome.ljust(larguras[i]) for i, nome in enumerate(colunas))
    print(cabecalho)
    print("-" * len(cabecalho))
    for linha in linhas:
        print("  ".join(str(valor).ljust(larguras[i]) for i, valor in enumerate(linha)))


def main() -> None:
    conexao = config.conectar()
    try:
        with conexao.cursor() as cursor:
            print(f"Banco: {config.BANCO} em {config.SERVIDOR}:{config.PORTA}\n")

            cursor.execute(
                "SELECT relname, n_live_tup FROM pg_stat_user_tables "
                "WHERE schemaname = 'public' ORDER BY relname"
            )
            contagens = cursor.fetchall()

            if not contagens:
                print("Nenhuma tabela encontrada. Rode antes: python criar_tabela.py")
                return

            print("Linhas por tabela")
            print("-" * 30)
            for nome, total in contagens:
                print(f"  {nome:<16} {total:>6} linha(s)")
            print()

            for titulo, sql in CONSULTAS:
                print(titulo)
                cursor.execute(sql)
                imprimir_tabela(cursor)
                print()
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
