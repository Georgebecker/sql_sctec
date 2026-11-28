"""Transforma a camada RAW (texto cru) na camada SILVER (dado tipado e conferido).

Uso: python pipeline_transformar.py

Problema: na camada RAW tudo é texto — data é "15/03/2026", valor é "1.234,56". Somar,
comparar ou ordenar texto desse jeito dá resultado errado (ordem alfabética, vírgula no
lugar do ponto).

Resolvi: copiar para a camada SILVER convertendo cada campo para o tipo certo e
calculando dois campos que a análise usa: valor_total e duracao_dias.

Outra saída: converter no Python, linha por linha. Funcionaria, mas seria lento em uma
base grande e a regra ficaria fora do banco — mais fácil de divergir.

Detalhe que engana no valor: "1.234,56" precisa perder o ponto de milhar ANTES de a
vírgula virar ponto decimal. Se inverter a ordem, sai 1.23456.
"""

import config

# 1) Esvaziar a SILVER antes de encher de novo (rodar duas vezes não duplica).
#    A ordem importa por causa das chaves estrangeiras: filhas antes da principal.
LIMPAR_SILVER = [
    "DELETE FROM silver_trajetos",
    "DELETE FROM silver_embarques",
    "DELETE FROM silver_gastos",
    "DELETE FROM silver_deslocamentos",
]

# 2) Copiar RAW -> SILVER convertendo os tipos.
SQL_DESLOCAMENTOS = """
INSERT INTO silver_deslocamentos (
    id_viagem, num_proposta, situacao, viagem_urgente,
    cod_orgao_superior, nome_orgao_superior,
    cod_orgao_solicitante, nome_orgao_solicitante,
    nome_viajante, cargo, data_inicio, data_fim, destinos, motivo,
    valor_diarias, valor_passagens, valor_devolucao, valor_outros_gastos
)
SELECT
    id_viagem, num_proposta, situacao, viagem_urgente,
    cod_orgao_superior, nome_orgao_superior,
    cod_orgao_solicitante, nome_orgao_solicitante,
    nome_viajante, cargo,
    TO_DATE(NULLIF(TRIM(data_inicio), ''), 'DD/MM/YYYY'),
    TO_DATE(NULLIF(TRIM(data_fim), ''), 'DD/MM/YYYY'),
    destinos, motivo,
    CAST(REPLACE(REPLACE(NULLIF(TRIM(valor_diarias),       ''), '.', ''), ',', '.') AS NUMERIC(10,2)),
    CAST(REPLACE(REPLACE(NULLIF(TRIM(valor_passagens),     ''), '.', ''), ',', '.') AS NUMERIC(10,2)),
    CAST(REPLACE(REPLACE(NULLIF(TRIM(valor_devolucao),     ''), '.', ''), ',', '.') AS NUMERIC(10,2)),
    CAST(REPLACE(REPLACE(NULLIF(TRIM(valor_outros_gastos), ''), '.', ''), ',', '.') AS NUMERIC(10,2))
FROM raw_deslocamentos
ON CONFLICT (id_viagem) DO NOTHING
"""

SQL_GASTOS = """
INSERT INTO silver_gastos (
    id_viagem, num_proposta, nome_orgao_pagador, nome_ug_pagadora, tipo_pagamento, valor
)
SELECT
    id_viagem, num_proposta, nome_orgao_pagador, nome_ug_pagadora, tipo_pagamento,
    CAST(REPLACE(REPLACE(NULLIF(TRIM(valor), ''), '.', ''), ',', '.') AS NUMERIC(10,2))
FROM raw_gastos
WHERE id_viagem IN (SELECT id_viagem FROM silver_deslocamentos)
"""

SQL_EMBARQUES = """
INSERT INTO silver_embarques (
    id_viagem, meio_transporte,
    pais_origem_ida, uf_origem_ida, cidade_origem_ida,
    pais_destino_ida, uf_destino_ida, cidade_destino_ida,
    valor_passagem, taxa_servico, data_emissao
)
SELECT
    id_viagem, meio_transporte,
    pais_origem_ida, uf_origem_ida, cidade_origem_ida,
    pais_destino_ida, uf_destino_ida, cidade_destino_ida,
    CAST(REPLACE(REPLACE(NULLIF(TRIM(valor_passagem), ''), '.', ''), ',', '.') AS NUMERIC(10,2)),
    CAST(REPLACE(REPLACE(NULLIF(TRIM(taxa_servico),   ''), '.', ''), ',', '.') AS NUMERIC(10,2)),
    TO_DATE(NULLIF(TRIM(data_emissao), ''), 'DD/MM/YYYY')
FROM raw_embarques
WHERE id_viagem IN (SELECT id_viagem FROM silver_deslocamentos)
"""

SQL_TRAJETOS = """
INSERT INTO silver_trajetos (
    id_viagem, sequencia_trecho,
    origem_data, origem_uf, origem_cidade,
    destino_data, destino_uf, destino_cidade,
    meio_transporte, numero_diarias
)
SELECT
    id_viagem,
    CAST(NULLIF(TRIM(sequencia_trecho), '') AS INTEGER),
    TO_DATE(NULLIF(TRIM(origem_data), ''), 'DD/MM/YYYY'), origem_uf, origem_cidade,
    TO_DATE(NULLIF(TRIM(destino_data), ''), 'DD/MM/YYYY'), destino_uf, destino_cidade,
    meio_transporte,
    CAST(REPLACE(REPLACE(NULLIF(TRIM(numero_diarias), ''), '.', ''), ',', '.') AS NUMERIC(10,2))
FROM raw_trajetos
WHERE id_viagem IN (SELECT id_viagem FROM silver_deslocamentos)
"""

# 3) Calcular os campos derivados da viagem.
#    valor_total = diárias + passagens + outros gastos - devoluções
#    COALESCE troca o campo vazio por zero; sem isso, um campo nulo anularia a soma toda.
SQL_CALCULOS = """
UPDATE silver_deslocamentos
SET valor_total = COALESCE(valor_diarias, 0)
                + COALESCE(valor_passagens, 0)
                + COALESCE(valor_outros_gastos, 0)
                - COALESCE(valor_devolucao, 0),
    duracao_dias = (data_fim - data_inicio)
"""

PASSOS = [
    ("silver_deslocamentos (principal)", SQL_DESLOCAMENTOS),
    ("silver_gastos", SQL_GASTOS),
    ("silver_embarques", SQL_EMBARQUES),
    ("silver_trajetos", SQL_TRAJETOS),
]


def main() -> None:
    print("=== FASE 2: TRANSFORMACAO + CAMADA SILVER ===")

    conexao = config.conectar(config.BANCO_PIPELINE)
    try:
        # Tudo em uma transação: ou a SILVER fica inteira e coerente, ou fica como
        # estava. Sem isso, um erro no meio deixaria meio caminho andado.
        with conexao:
            with conexao.cursor() as cursor:
                print("[1/3] Esvaziando as tabelas SILVER...")
                for comando in LIMPAR_SILVER:
                    cursor.execute(comando)

                print("[2/3] Copiando e convertendo RAW -> SILVER...")
                for nome, sql in PASSOS:
                    cursor.execute(sql)
                    print(f"      {nome}: {cursor.rowcount} linha(s)")

                print("[3/3] Calculando valor_total e duracao_dias...")
                cursor.execute(SQL_CALCULOS)
                print(f"      silver_deslocamentos atualizada: {cursor.rowcount} linha(s)")
    finally:
        conexao.close()

    print("=== Camada SILVER concluída ===")
    print("Próximo passo: python pipeline_analisar.py")


if __name__ == "__main__":
    main()
