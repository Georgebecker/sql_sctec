"""Responde quatro perguntas de negócio sobre a camada SILVER e salva os gráficos.

Uso: python pipeline_analisar.py

Problema: o notebook do professor (3_analise.ipynb) mostra os gráficos na tela do
Jupyter. Aqui eu rodo no terminal, onde não existe tela para o gráfico aparecer — e eu
queria guardar o resultado para olhar depois.

Resolvi: as mesmas quatro perguntas, com pandas + SQLAlchemy, e o gráfico salvo em
saidas/pipeline/*.png (pasta ignorada pelo git, para não encher o repositório).

Outra saída: usar plt.show() como no notebook. Funciona no Jupyter e falha aqui, porque
o terminal não desenha imagem.

As perguntas são as do professor:
    1. Em quais meses há mais viagens?
    2. Quais órgãos concentram os maiores gastos?
    3. Como o dinheiro se divide entre diárias, passagens, outros gastos e devoluções?
    4. Quais UFs aparecem mais como destino dos trechos?
"""

from pathlib import Path

import matplotlib

# Backend "Agg" desenha sem precisar de janela: é o que permite salvar arquivo no
# terminal. Tem que ser definido antes de importar pyplot.
matplotlib.use("Agg")

import matplotlib.pyplot as plt  # noqa: E402
import pandas as pd  # noqa: E402
from sqlalchemy import URL, create_engine  # noqa: E402

import config  # noqa: E402

PASTA_SAIDA = Path(__file__).resolve().parent / "saidas" / "pipeline"

SQL_MENSAL = """
SELECT DATE_TRUNC('month', data_inicio)::date AS mes,
       COUNT(*)                                AS qtd_viagens,
       SUM(valor_total)                        AS valor_total,
       COUNT(valor_total)                      AS qtd_com_valor_total
FROM silver_deslocamentos
WHERE data_inicio IS NOT NULL
GROUP BY 1
ORDER BY 1
"""

SQL_ORGAOS = """
SELECT cod_orgao_superior,
       nome_orgao_superior              AS orgao,
       COUNT(*)                         AS qtd_viagens,
       COUNT(valor_total)               AS qtd_com_valor_total,
       SUM(valor_total)                 AS gasto_total,
       ROUND(AVG(valor_total), 2)       AS gasto_medio
FROM silver_deslocamentos
GROUP BY cod_orgao_superior, nome_orgao_superior
HAVING COUNT(valor_total) > 0
ORDER BY gasto_total DESC, orgao, cod_orgao_superior NULLS LAST
LIMIT 10
"""

SQL_COMPOSICAO = """
SELECT SUM(valor_diarias)       AS diarias,
       SUM(valor_passagens)     AS passagens,
       SUM(valor_outros_gastos) AS outros_gastos,
       SUM(valor_devolucao)     AS devolucoes,
       COUNT(valor_diarias)     AS n_diarias,
       COUNT(valor_passagens)   AS n_passagens,
       COUNT(valor_outros_gastos) AS n_outros_gastos,
       COUNT(valor_devolucao)   AS n_devolucoes
FROM silver_deslocamentos
"""

SQL_DESTINOS = """
SELECT UPPER(BTRIM(destino_uf))     AS uf_destino,
       COUNT(DISTINCT id_viagem)    AS qtd_viagens
FROM silver_trajetos
WHERE NULLIF(BTRIM(destino_uf), '') IS NOT NULL
GROUP BY 1
ORDER BY qtd_viagens DESC, uf_destino
LIMIT 10
"""

SQL_COBERTURA = """
SELECT 'raw_deslocamentos'    AS tabela, COUNT(*) AS linhas FROM raw_deslocamentos
UNION ALL SELECT 'raw_gastos',           COUNT(*) FROM raw_gastos
UNION ALL SELECT 'raw_embarques',        COUNT(*) FROM raw_embarques
UNION ALL SELECT 'raw_trajetos',         COUNT(*) FROM raw_trajetos
UNION ALL SELECT 'silver_deslocamentos', COUNT(*) FROM silver_deslocamentos
UNION ALL SELECT 'silver_gastos',        COUNT(*) FROM silver_gastos
UNION ALL SELECT 'silver_embarques',     COUNT(*) FROM silver_embarques
UNION ALL SELECT 'silver_trajetos',      COUNT(*) FROM silver_trajetos
"""


def conectar():
    """Abre uma engine do SQLAlchemy com os valores do config.py.

    Uso SQLAlchemy (e não o psycopg2 puro) porque é o caminho que o pandas conhece:
    `read_sql_query` aceita a engine direto, sem aviso de compatibilidade.
    """
    url = URL.create(
        drivername="postgresql+psycopg2",
        username=config.USUARIO,
        password=config.SENHA,
        host=config.SERVIDOR,
        port=config.PORTA,
        database=config.BANCO_PIPELINE,
    )
    return create_engine(url, connect_args={"connect_timeout": 5})


def formatar_reais(valor, posicao=None) -> str:
    """Deixa o número no padrão brasileiro: R$ 1.234,56."""
    return "R$ " + f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def grafico_barras(dados: pd.DataFrame, categoria: str, metrica: str, titulo: str,
                   eixo_x: str, arquivo: Path, monetario: bool = False) -> None:
    """Desenha barras horizontais com o maior valor no topo e salva em PNG."""
    dados = dados.dropna(subset=[metrica])
    if dados.empty:
        print(f"      (sem dado para o gráfico: {titulo})")
        return

    figura, eixo = plt.subplots(figsize=(12, max(4, len(dados) * 0.48 + 1.5)))
    posicoes = range(len(dados))
    eixo.barh(posicoes, dados[metrica])
    eixo.set_yticks(list(posicoes), labels=dados[categoria])
    eixo.invert_yaxis()  # maior valor em cima
    eixo.set_title(titulo)
    eixo.set_xlabel(eixo_x)
    eixo.grid(axis="x", alpha=0.25)
    eixo.set_axisbelow(True)

    for posicao, valor in zip(posicoes, dados[metrica]):
        rotulo = formatar_reais(valor) if monetario else f"{valor:,.0f}"
        eixo.text(valor, posicao, "  " + rotulo, va="center", fontsize=8)

    plt.tight_layout()
    figura.savefig(arquivo, dpi=110)
    plt.close(figura)
    print(f"      gráfico salvo: {arquivo.relative_to(Path(__file__).resolve().parent)}")


def main() -> None:
    PASTA_SAIDA.mkdir(parents=True, exist_ok=True)
    engine = conectar()

    try:
        print(f"Banco: {config.BANCO_PIPELINE} em {config.SERVIDOR}:{config.PORTA}\n")
        print("Linhas por tabela")
        print("-" * 34)
        print(pd.read_sql_query(SQL_COBERTURA, engine).to_string(index=False))
        print()

        # 1) Viagens por mês
        print("1) Viagens por mês")
        mensal = pd.read_sql_query(SQL_MENSAL, engine)
        print(mensal.to_string(index=False))
        if not mensal.empty:
            mensal["mes"] = pd.to_datetime(mensal["mes"])
            figura, eixo = plt.subplots(figsize=(12, 5))
            eixo.plot(mensal["mes"], mensal["qtd_viagens"], marker="o")
            eixo.set_title("Evolução mensal da quantidade de viagens")
            eixo.set_xlabel("Mês de início")
            eixo.set_ylabel("Quantidade de viagens")
            eixo.grid(alpha=0.25)
            figura.autofmt_xdate()
            plt.tight_layout()
            destino = PASTA_SAIDA / "01-viagens-por-mes.png"
            figura.savefig(destino, dpi=110)
            plt.close(figura)
            print(f"      gráfico salvo: {destino.relative_to(Path(__file__).resolve().parent)}")
        print()

        # 2) Top 10 órgãos por gasto
        print("2) Top 10 órgãos superiores por gasto")
        orgaos = pd.read_sql_query(SQL_ORGAOS, engine)
        print(orgaos.to_string(index=False))
        grafico_barras(
            orgaos, "orgao", "gasto_total",
            "Top 10 órgãos superiores por gasto registrado",
            "Gasto total", PASTA_SAIDA / "02-top-10-orgaos.png", monetario=True,
        )
        print()

        # 3) Composição financeira
        print("3) Composição financeira das viagens")
        totais = pd.read_sql_query(SQL_COMPOSICAO, engine)
        componentes = {
            "Diárias": "diarias",
            "Passagens": "passagens",
            "Outros gastos": "outros_gastos",
            "Devoluções": "devolucoes",
        }
        composicao = pd.DataFrame([
            {
                "componente": nome,
                "valor": totais.loc[0, coluna],
                "qtd_com_valor": totais.loc[0, "n_" + coluna],
            }
            for nome, coluna in componentes.items()
        ])
        composicao["valor"] = pd.to_numeric(composicao["valor"], errors="coerce")
        print(composicao.to_string(index=False))
        validos = composicao.dropna(subset=["valor"])
        if not validos.empty:
            figura, eixo = plt.subplots(figsize=(10, 5))
            eixo.bar(validos["componente"], validos["valor"])
            eixo.set_title("Composição financeira das viagens")
            eixo.set_ylabel("Valor registrado")
            eixo.yaxis.set_major_formatter(plt.FuncFormatter(formatar_reais))
            eixo.axhline(0, linewidth=0.8)
            eixo.grid(axis="y", alpha=0.25)
            eixo.set_axisbelow(True)
            plt.tight_layout()
            destino = PASTA_SAIDA / "03-composicao-financeira.png"
            figura.savefig(destino, dpi=110)
            plt.close(figura)
            print(f"      gráfico salvo: {destino.relative_to(Path(__file__).resolve().parent)}")
        print()

        # 4) UFs de destino
        print("4) Top 10 UFs de destino dos trechos")
        destinos = pd.read_sql_query(SQL_DESTINOS, engine)
        print(destinos.to_string(index=False))
        grafico_barras(
            destinos, "uf_destino", "qtd_viagens",
            "Top 10 UFs de destino dos trechos", "Viagens distintas",
            PASTA_SAIDA / "04-ufs-destino.png",
        )
    finally:
        engine.dispose()

    print(f"\nPronto. Os gráficos estão em {PASTA_SAIDA}")


if __name__ == "__main__":
    main()
