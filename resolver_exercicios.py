"""Executa as respostas de ``sql/exercicio_sql_respostas.sql`` no banco e mostra o resultado.

Por que existe: as respostas do exercício ficam num arquivo `.sql` (fonte única,
legível por quem estuda), e este script é o "corretor automático": ele lê cada
bloco marcado com ``-- @questao N | título``, executa e imprime a tabela que o
PostgreSQL devolveu. Assim a resposta que aparece na tela é exatamente a que está
escrita no arquivo — não existe uma cópia que possa ficar diferente.

Uso:
    python resolver_exercicios.py                 # as sete questões
    python resolver_exercicios.py -q 3            # só a questão 3
    python resolver_exercicios.py -q 5 --mostrar-sql   # mostra o SQL antes do resultado

A conexão vem de ``config.conectar()``; nada de senha escrita neste arquivo.
"""

import argparse
import re
from decimal import Decimal
from pathlib import Path

import config

ARQUIVO_RESPOSTAS = Path(__file__).resolve().parent / "sql" / "exercicio_sql_respostas.sql"

# O marcador é o "índice do livro": o que vier depois dele até o próximo
# marcador pertence àquela questão. `re.MULTILINE` faz o ^ valer em cada linha.
MARCADOR = re.compile(r"^-- @questao (\d+) \| (.+)$", re.MULTILINE)


def carregar_questoes(caminho: Path = ARQUIVO_RESPOSTAS) -> list:
    """Lê o arquivo .sql e devolve uma lista de (número, título, bloco SQL).

    A leitura é feita uma única vez, em memória, porque o arquivo é pequeno —
    como abrir o caderno, separar as páginas por assunto e guardar cada monte.
    """
    texto = caminho.read_text(encoding="utf-8")
    marcadores = list(MARCADOR.finditer(texto))

    questoes = []
    for indice, marcador in enumerate(marcadores):
        inicio_do_bloco = marcador.end()
        # O bloco termina onde começa o próximo marcador (ou no fim do arquivo).
        fim_do_bloco = (
            marcadores[indice + 1].start() if indice + 1 < len(marcadores) else len(texto)
        )
        numero = int(marcador.group(1))
        titulo = marcador.group(2).strip()
        bloco = texto[inicio_do_bloco:fim_do_bloco].strip()
        questoes.append((numero, titulo, bloco))
    return questoes


def somente_sql(bloco: str) -> str:
    """Remove as linhas que são só comentário (``-- ...``), preservando o SQL.

    Serve para a impressão ficar curta: o comentário didático já está no arquivo,
    na tela interessa o comando que o banco recebeu.
    """
    linhas = [linha for linha in bloco.splitlines() if not linha.strip().startswith("--")]
    return "\n".join(linhas).strip()


def formatar_valor(valor) -> str:
    """Transforma o valor devolvido pelo banco em texto de largura previsível.

    ``Decimal`` é o tipo que o PostgreSQL usa para dinheiro; mostrar sempre com
    duas casas evita a impressão feia de ``58806.26`` no meio de ``23376.2``.
    ``None`` vira ``NULL`` em maiúsculas, o nome que o SQL usa.
    """
    if valor is None:
        return "NULL"
    if isinstance(valor, Decimal):
        return f"{valor:.2f}"
    return str(valor)


def imprimir_tabela(cursor, limite: int) -> None:
    """Imprime as linhas da última consulta alinhadas como uma planilha.

    O terminal não tem tabela: o alinhamento é feito calculando a largura de cada
    coluna pelo maior texto dela (inclusive o cabeçalho) e preenchendo com espaços.
    Quando a consulta devolve muitas linhas, mostra só as primeiras e avisa
    quantas ficaram de fora — melhor do que despejar 653 linhas na tela.
    """
    colunas = [descricao[0] for descricao in cursor.description]
    linhas = cursor.fetchall()

    larguras = [len(nome) for nome in colunas]
    for linha in linhas:
        for indice, valor in enumerate(linha):
            larguras[indice] = max(larguras[indice], len(formatar_valor(valor)))

    cabecalho = "  ".join(nome.ljust(larguras[i]) for i, nome in enumerate(colunas))
    print(cabecalho)
    print("-" * len(cabecalho))
    for linha in linhas[:limite]:
        print("  ".join(formatar_valor(valor).ljust(larguras[i]) for i, valor in enumerate(linha)))

    if len(linhas) > limite:
        print(f"... mostrando {limite} de {len(linhas)} linha(s)")
    else:
        print(f"({len(linhas)} linha(s))")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Executa as respostas do exercício e mostra o resultado de cada questão."
    )
    parser.add_argument("-q", "--questao", type=int, help="número da questão (padrão: todas)")
    parser.add_argument(
        "-l", "--limite", type=int, default=10, help="linhas exibidas por questão (padrão: 10)"
    )
    parser.add_argument(
        "--mostrar-sql", action="store_true", help="imprime o SQL de cada questão antes do resultado"
    )
    argumentos = parser.parse_args()

    questoes = carregar_questoes()
    escolhidas = [
        questao for questao in questoes if argumentos.questao in (None, questao[0])
    ]
    if not escolhidas:
        disponiveis = ", ".join(str(numero) for numero, _, _ in questoes)
        print(f"Questão {argumentos.questao} não encontrada. Disponíveis: {disponiveis}.")
        return

    conexao = config.conectar()
    try:
        with conexao.cursor() as cursor:
            for numero, titulo, bloco in escolhidas:
                cabecalho = f"QUESTÃO {numero:02d} — {titulo}"
                print(cabecalho)
                print("=" * len(cabecalho))
                if argumentos.mostrar_sql:
                    print(somente_sql(bloco))
                    print()

                # Um bloco pode ter mais de um comando (a questão 7 cria a view e
                # depois a consulta). O psycopg2 executa os dois e o `description`
                # se refere ao último, que é justamente o SELECT do resultado.
                cursor.execute(bloco)
                if "CREATE OR REPLACE VIEW" in bloco.upper():
                    print("View vw_relatorio_vendas criada/atualizada no banco.\n")

                if cursor.description is None:
                    print("(comando executado; nenhuma linha para mostrar)\n")
                    conexao.commit()
                    continue

                imprimir_tabela(cursor, argumentos.limite)
                print()

                # SELECT não precisa de commit, mas CREATE VIEW precisa: sem esta
                # confirmação a view desapareceria ao fechar a conexão.
                conexao.commit()
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
