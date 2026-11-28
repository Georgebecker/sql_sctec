"""Baixa o zip de dados e carrega os quatro CSVs na camada RAW do banco.

Uso: python pipeline_extrair.py                  # tenta baixar do Google Drive
     python pipeline_extrair.py --zip caminho.zip # usa um zip que já está no disco

Problema: o professor guarda os dados num zip do Google Drive (gdown). Aqui o download
foi bloqueado na minha rede, então eu precisava de um jeito de rodar o pipeline sem
depender dele — e sem mentir dizendo que baixou.

Resolvi: se o zip já existir em data/raw/bases.zip, o script usa; se não existir, tenta
baixar; se o download falhar, para e explica o que fazer (incluindo gerar um zip de
teste com pipeline_dados_teste.py). O --zip serve para apontar outro arquivo.

Por que a carga é em blocos: os CSVs do Portal da Transparência são grandes. Ler tudo de
uma vez enche a memória; em blocos de 100 linhas, o computador respira.

Detalhe que engana: o INSERT usa a ordem das colunas da tabela, sem escrever os nomes.
Então o CSV precisa ter exatamente as mesmas colunas, na mesma ordem do .sql do
professor. Se a ordem mudar, o dado entra trocado sem dar erro.
"""

import argparse
import zipfile
from pathlib import Path

import pandas as pd

import config

PASTA_DADOS = Path(__file__).resolve().parent / "data" / "raw"
ARQUIVO_ZIP = PASTA_DADOS / "bases.zip"

# Id do arquivo no Google Drive, o mesmo do config.py do professor.
DRIVE_FILE_ID = "1mJAs3_cKk_HBXIUhCIj_f42YyIspet1"

# Cada arquivo do zip e a tabela RAW que recebe as linhas dele.
ARQUIVOS = {
    "deslocamentos": {"csv": "deslocamentos.csv", "tabela": "raw_deslocamentos"},
    "gastos": {"csv": "gastos.csv", "tabela": "raw_gastos"},
    "embarques": {"csv": "embarques.csv", "tabela": "raw_embarques"},
    "trajetos": {"csv": "trajetos.csv", "tabela": "raw_trajetos"},
}

# Características dos arquivos do Portal da Transparência.
CSV_SEPARADOR = ";"
CSV_ENCODING = "latin-1"  # acentuação no padrão ISO-8859-1
TAMANHO_BLOCO = 100


def garantir_zip(caminho: Path) -> Path:
    """Devolve o caminho do zip, baixando se necessário.

    Quando o download falha, a mensagem diz o que fazer — em vez de deixar um erro de
    rede na tela, que não ajuda em nada.
    """
    if caminho.exists():
        print(f"[1/3] Zip já está no disco: {caminho}")
        return caminho

    print("[1/3] Baixando o zip do Google Drive...")
    try:
        import gdown

        PASTA_DADOS.mkdir(parents=True, exist_ok=True)
        gdown.download(id=DRIVE_FILE_ID, output=str(caminho), quiet=False)
    except Exception as erro:  # noqa: BLE001 - qualquer falha vira explicação
        raise SystemExit(
            "Não consegui baixar o zip de dados.\n"
            f"Motivo: {erro}\n"
            "Como resolver, escolha um:\n"
            f"  1) baixe o arquivo no navegador e salve como {caminho}\n"
            "  2) rode: python pipeline_dados_teste.py  (gera um zip pequeno de teste)\n"
            f"  3) use outro zip: python pipeline_extrair.py --zip <arquivo.zip>"
        ) from erro

    if not caminho.exists():
        raise SystemExit(
            f"O download terminou sem criar {caminho}.\n"
            "Rode python pipeline_dados_teste.py para gerar um zip de teste."
        )
    return caminho


def carregar_csv(conexao, zip_aberto: zipfile.ZipFile, nome_csv: str, tabela: str) -> int:
    """Le um CSV de dentro do zip e grava todas as linhas na tabela RAW."""
    print(f"      Carregando {tabela}...")

    with conexao.cursor() as cursor:
        # TRUNCATE antes de carregar: rodar de novo não duplica dado.
        cursor.execute(f"TRUNCATE TABLE {tabela}")

        total = 0
        with zip_aberto.open(nome_csv) as arquivo:
            pedacos = pd.read_csv(
                arquivo,
                sep=CSV_SEPARADOR,
                encoding=CSV_ENCODING,
                dtype=str,  # tudo como texto: a camada RAW guarda o dado cru
                keep_default_na=False,  # campo vazio vira "", não NaN
                chunksize=TAMANHO_BLOCO,
            )

            for pedaco in pedacos:
                linhas = pedaco.values.tolist()

                # Um marcador %s por coluna: a mesma função serve para arquivos com
                # quantidades diferentes de colunas.
                marcadores = ", ".join(["%s"] * len(pedaco.columns))
                cursor.executemany(
                    f"INSERT INTO {tabela} VALUES ({marcadores})", linhas
                )
                total += len(linhas)

    conexao.commit()
    print(f"      -> {total} linha(s) em {tabela}")
    return total


def main() -> None:
    parser = argparse.ArgumentParser(description="Carrega os CSVs na camada RAW.")
    parser.add_argument(
        "--zip",
        type=Path,
        default=ARQUIVO_ZIP,
        help=f"arquivo zip com os CSVs (padrão: {ARQUIVO_ZIP})",
    )
    argumentos = parser.parse_args()

    print("=== FASE 1: EXTRACAO + CAMADA RAW ===")

    conexao = config.conectar(config.BANCO_PIPELINE)
    try:
        caminho = garantir_zip(argumentos.zip)

        print("[2/3] Abrindo o zip...")
        print("[3/3] Carregando as 4 tabelas RAW...")
        with zipfile.ZipFile(caminho) as zip_aberto:
            for arquivo in ARQUIVOS.values():
                carregar_csv(conexao, zip_aberto, arquivo["csv"], arquivo["tabela"])
    finally:
        conexao.close()

    print("=== Camada RAW concluída ===")
    print("Próximo passo: python pipeline_transformar.py")


if __name__ == "__main__":
    main()
