"""Gera um zip pequeno, no mesmo formato do professor, para testar o pipeline.

Uso: python pipeline_dados_teste.py            # cria data/raw/bases_teste.zip
     python pipeline_dados_teste.py --meses 24 # mais meses de histórico

Problema: o pipeline do professor depende de um zip do Google Drive. Na minha rede esse
download é bloqueado, então eu não tinha como testar a carga e a transformação.

Resolvi: gerar um zip de mentira, mas com o formato certo — mesmas colunas, mesma ordem,
separador ";", acentuação latin-1, data "DD/MM/AAAA" e valor "1.234,56". Assim o mesmo
pipeline roda igual ao do dado real.

Outra saída: inventar os dados direto no banco, sem CSV. Não serve, porque o objetivo é
testar justamente a leitura do CSV e a conversão de texto para número e data.

Atenção: este dado é inventado. Serve para testar o código, não para tirar conclusão.
"""

import argparse
import io
import random
import zipfile
from pathlib import Path

PASTA_DADOS = Path(__file__).resolve().parent / "data" / "raw"
ARQUIVO_SAIDA = PASTA_DADOS / "bases_teste.zip"

# A ordem das colunas aqui é a mesma das tabelas raw_* do .sql do professor. Não é
# capricho: a carga usa "INSERT INTO tabela VALUES (...)" sem nomear coluna, então
# ordem diferente grava o dado no campo errado, sem dar erro.
COLUNAS_DESLOCAMENTOS = [
    "id_viagem", "num_proposta", "situacao", "viagem_urgente", "justificativa_urgencia",
    "cod_orgao_superior", "nome_orgao_superior", "cod_orgao_solicitante",
    "nome_orgao_solicitante", "cpf_viajante", "nome_viajante", "cargo", "funcao",
    "descricao_funcao", "data_inicio", "data_fim", "destinos", "motivo",
    "valor_diarias", "valor_passagens", "valor_devolucao", "valor_outros_gastos",
]
COLUNAS_GASTOS = [
    "id_viagem", "num_proposta", "cod_orgao_superior", "nome_orgao_superior",
    "cod_orgao_pagador", "nome_orgao_pagador", "cod_ug_pagadora", "nome_ug_pagadora",
    "tipo_pagamento", "valor",
]
COLUNAS_EMBARQUES = [
    "id_viagem", "num_proposta", "meio_transporte",
    "pais_origem_ida", "uf_origem_ida", "cidade_origem_ida",
    "pais_destino_ida", "uf_destino_ida", "cidade_destino_ida",
    "pais_origem_volta", "uf_origem_volta", "cidade_origem_volta",
    "pais_destino_volta", "uf_destino_volta", "cidade_destino_volta",
    "valor_passagem", "taxa_servico", "data_emissao", "hora_emissao",
]
COLUNAS_TRAJETOS = [
    "id_viagem", "num_proposta", "sequencia_trecho", "origem_data", "origem_pais",
    "origem_uf", "origem_cidade", "destino_data", "destino_pais", "destino_uf",
    "destino_cidade", "meio_transporte", "numero_diarias", "missao",
]

ORGAOS = [
    ("26000", "Ministério da Educação"),
    ("36000", "Ministério da Saúde"),
    ("39000", "Ministério de Minas e Energia"),
]
CIDADES = [
    ("DF", "Brasília"), ("SP", "São Paulo"), ("RJ", "Rio de Janeiro"),
    ("MG", "Belo Horizonte"), ("BA", "Salvador"), ("PE", "Recife"),
    ("RS", "Porto Alegre"), ("AM", "Manaus"),
]


def dinheiro(valor: float) -> str:
    """Converte 1234.5 para o texto brasileiro "1.234,50"."""
    return f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main() -> None:
    parser = argparse.ArgumentParser(description="Gera um zip de teste do pipeline.")
    parser.add_argument("--meses", type=int, default=12, help="meses de histórico (padrão: 12)")
    parser.add_argument("--viagens", type=int, default=40, help="quantidade de viagens (padrão: 40)")
    parser.add_argument("--saida", type=Path, default=ARQUIVO_SAIDA)
    argumentos = parser.parse_args()

    # Semente fixa: rodar duas vezes gera exatamente os mesmos números (regra do projeto).
    sorteio = random.Random(20261127)

    deslocamentos, gastos, embarques, trajetos = [], [], [], []

    for numero in range(1, argumentos.viagens + 1):
        id_viagem = f"{202500000 + numero}"
        cod_orgao, nome_orgao = ORGAOS[numero % len(ORGAOS)]

        # Espalha as viagens pelos meses pedidos, começando em janeiro de 2025.
        mes = (numero % argumentos.meses) + 1
        ano = 2025 + (mes - 1) // 12
        mes = ((mes - 1) % 12) + 1
        dia_inicio = sorteio.randint(1, 20)
        dias = sorteio.randint(1, 8)
        data_inicio = f"{dia_inicio:02d}/{mes:02d}/{ano:04d}"
        data_fim = f"{min(dia_inicio + dias, 28):02d}/{mes:02d}/{ano:04d}"

        uf_origem, cidade_origem = CIDADES[numero % len(CIDADES)]
        uf_destino, cidade_destino = CIDADES[(numero + 3) % len(CIDADES)]

        diarias = sorteio.choice([0, 350.0, 780.5, 1234.56, 2450.0])
        passagens = sorteio.choice([0, 890.4, 1560.0, 2310.75])
        devolucao = sorteio.choice([0, 0, 0, 120.0])
        outros = sorteio.choice([0, 45.9, 320.25])

        # Uma viagem de cada dez vem sem valor de diárias, para o pipeline ter nulo
        # para tratar (é o mesmo tipo de sujeira que aparece no dado real).
        texto_diarias = "" if numero % 10 == 0 else dinheiro(diarias)

        deslocamentos.append([
            id_viagem, f"PROP{numero:04d}", "REALIZADA", "NÃO", "",
            cod_orgao, nome_orgao, cod_orgao, nome_orgao,
            f"***{numero:06d}**", f"Servidor {numero}", "Analista", "ANALISTA", "",
            data_inicio, data_fim, f"{cidade_origem}/{uf_origem}", "Reunião de trabalho",
            texto_diarias, dinheiro(passagens), dinheiro(devolucao), dinheiro(outros),
        ])

        for tipo, valor in (("Diárias", diarias), ("Passagens", passagens)):
            if valor == 0:
                continue
            gastos.append([
                id_viagem, f"PROP{numero:04d}", cod_orgao, nome_orgao,
                cod_orgao, nome_orgao, f"UG{numero:03d}", f"UG {nome_orgao}",
                tipo, dinheiro(valor),
            ])

        embarques.append([
            id_viagem, f"PROP{numero:04d}", sorteio.choice(["AÉREO", "RODOVIÁRIO"]),
            "BRASIL", uf_origem, cidade_origem,
            "BRASIL", uf_destino, cidade_destino,
            "BRASIL", uf_destino, cidade_destino,
            "BRASIL", uf_origem, cidade_origem,
            dinheiro(passagens), dinheiro(35.0), data_inicio, "08:30",
        ])

        trechos = 1 + (numero % 3 == 0)  # de vez em quando a viagem tem dois trechos
        for sequencia in range(1, trechos + 1):
            trajetos.append([
                id_viagem, f"PROP{numero:04d}", str(sequencia),
                data_inicio, "BRASIL", uf_origem, cidade_origem,
                data_fim, "BRASIL", uf_destino, cidade_destino,
                "AÉREO", dinheiro(max(diarias, 0)), "NÃO",
            ])

    tabelas = {
        "deslocamentos.csv": (COLUNAS_DESLOCAMENTOS, deslocamentos),
        "gastos.csv": (COLUNAS_GASTOS, gastos),
        "embarques.csv": (COLUNAS_EMBARQUES, embarques),
        "trajetos.csv": (COLUNAS_TRAJETOS, trajetos),
    }

    argumentos.saida.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(argumentos.saida, "w", zipfile.ZIP_DEFLATED) as zip_saida:
        for nome, (colunas, linhas) in tabelas.items():
            buffer = io.StringIO()
            buffer.write(";".join(colunas) + "\n")
            for linha in linhas:
                buffer.write(";".join(str(campo) for campo in linha) + "\n")
            # latin-1 é o encoding dos arquivos originais; gravar igual evita
            # diferença entre o teste e a carga de verdade.
            zip_saida.writestr(nome, buffer.getvalue().encode("latin-1"))

    print(f"Zip de teste criado: {argumentos.saida}")
    for nome, (_, linhas) in tabelas.items():
        print(f"  {nome}: {len(linhas)} linha(s)")
    print("\nDado inventado, só para testar o código. Para carregar:")
    print(f"  python pipeline_extrair.py --zip {argumentos.saida}")


if __name__ == "__main__":
    main()
