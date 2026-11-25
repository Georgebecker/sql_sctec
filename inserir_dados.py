"""Carrega os dados de exemplo: a base da aula mais um volume gerado para treinar.

Duas camadas, nesta ordem:

1. **Aula (literal)** — 20 clientes, 12 produtos, 30 vendas e 35 status copiados de
   ``sql/criar_atualizar_alterar_deletar.sql`` (material do professor Clebson Souza),
   com os "defeitos" de propósito:
   espaços sobrando nos nomes, e-mail vazio (``''``), cidade e idade nulas, status em
   minúsculas, status com espaço no fim, uma venda sem nenhum registro de status e
   outra com status nulo.
2. **Volume (gerado)** — mais 60 clientes, 18 produtos, 200 vendas e o histórico de
   status correspondente, criados por ``random`` com semente fixa. Serve para
   ``GROUP BY``, ``JOIN`` e média/contagem deixarem de ter meia dúzia de linhas.

Analogia: a primeira camada é o caderno de exercícios do professor, com os erros que
ele plantou de propósito; a segunda é o "estoque de recheio" — dados parecidos, porém
em quantidade suficiente para os relatórios fazerem sentido.

Uso: python inserir_dados.py

Atenção: o script esvazia as quatro tabelas antes de carregar (TRUNCATE ... RESTART
IDENTITY). Rodar de novo devolve sempre a mesma base, com os mesmos ids — as vendas
apontam para cliente_id/produto_id, então ids embaralhados quebrariam as relações.
A semente vem de ``SEMENTE_ALEATORIA`` no ``.env`` (padrão 42): mudar o número muda
o recheio, mas nunca a base da aula.
"""

import os
import random
import unicodedata
from datetime import date, datetime, time, timedelta

import config

# (cliente, email, cidade, estado, idade, observacoes, data_cadastro)
CLIENTES_AULA = [
    ("Ana Martins", "ana.martins@gmail.com", "Joinville", "SC", 28, None, "2025-09-10"),
    ("Bruno Lima", "bruno.lima@outlook.com", "Blumenau", "SC", 42, None, "2025-10-01"),
    ("  Carla Weber  ", " carla.weber@gmail.com ", "Florianópolis", "SC", 32, "Cliente frequente", "2025-11-22"),
    ("Diego Ribeiro", "diego.ribeiro@yahoo.com", "Chapecó", "SC", 25, None, "2025-12-01"),
    ("Elisa Souza", "elisa.souza@outlook.com", "Itajaí", "SC", 52, "Cliente empresarial", "2025-12-15"),
    ("fernanda müller", "fernanda.muller@gmail.com", " Criciúma ", "SC", 37, None, "2026-01-12"),
    ("Gustavo Oliveira", "gustavo.oliveira@gmail.com", "Curitiba", "PR", 22, None, "2026-01-31"),
    ("Helena Prado", "helena.prado@outlook.com", "São Paulo", "SP", 30, None, "2026-02-15"),
    ("Igor Santos", "igor.santos@gmail.com", "Campinas", "SP", 45, "Cliente frequente", "2026-02-20"),
    ("Júlia Carvalho", "julia.carvalho@yahoo.com", "Belo Horizonte", "MG", 34, None, "2026-03-01"),
    ("Lucas Almeida", "lucas.almeida@outlook.com", "Uberlândia", "MG", 62, None, "2026-03-10"),
    ("Marina Costa", "marina.costa@gmail.com", "Porto Alegre", "RS", 29, None, "2026-04-01"),
    ("Natália Pires", "natalia.pires@gmail.com", "Recife", "PE", 41, None, "2026-04-15"),
    ("Otávio Ferreira", "otavio.ferreira@outlook.com", "Olinda", "PE", 26, None, "2026-04-30"),
    ("Patrícia Nunes", "patricia.nunes@gmail.com", "Rio de Janeiro", "RJ", 50, None, "2026-05-01"),
    ("Rafael Teixeira", "rafael.teixeira@outlook.com", "São José", "SC", 31, None, "2026-05-18"),
    ("Sofia Andrade", "SOFIA.ANDRADE@GMAIL.COM", None, "SC", None, None, "2026-07-10"),
    ("Thiago  Costa", "", "São Paulo", "SP", 20, None, None),
    ("Valéria Souza", "valeria.souza@yahoo.com", "Juiz de Fora", "MG", 38, None, "2026-06-01"),
    ("William Rocha", "william.rocha@gmail.com", "Lages", "sc", 43, None, "2026-05-03"),
]

# (produto, preco)
PRODUTOS_AULA = [
    ("Notebook 15 Polegadas", 3499.90),
    ("Mouse Sem Fio", 75.90),
    ("Teclado Mecânico", 299.90),
    ("  SSD 500GB  ", 389.90),
    ("Monitor 24 Polegadas", 899.00),
    ("Cadeira Ergonômica", 1299.90),
    ("Fone Bluetooth", 199.99),
    ("Impressora Laser", 1590.00),
    ("Cabo HDMI 2m", 39.90),
    ("Webcam Full HD", 249.00),
    ("HD Externo 1TB", 450.00),
    ("suporte para notebook  ", 89.90),
]

# (cliente_id, produto_id, data_venda, hora_venda, data_hora_registro, quantidade, valor_total)
VENDAS_AULA = [
    (1, 1, "2025-11-18", "09:10:00", "2025-11-18 09:10:00", 1, 3499.90),
    (1, 2, "2025-12-02", "14:40:00", "2025-12-02 14:40:00", 2, 151.80),
    (3, 4, "2026-01-10", "10:15:00", "2026-01-10 10:15:00", 3, 1169.70),
    (4, 9, "2026-01-18", "11:20:00", "2026-01-18 11:20:00", 5, 199.50),
    (5, 6, "2026-02-03", "16:35:00", "2026-02-03 16:35:00", 2, 2599.80),
    (6, 3, "2026-02-14", "13:50:00", "2026-02-14 13:50:00", 2, 599.80),
    (7, 7, "2026-03-02", "09:05:00", "2026-03-02 09:05:00", 4, 799.96),
    (8, 5, "2026-03-10", "15:40:00", "2026-03-10 15:40:00", 3, 2697.00),
    (9, 8, "2026-03-22", "14:00:00", "2026-03-22 14:00:00", 2, 3180.00),
    (10, 1, "2026-04-04", "10:10:00", "2026-04-04 10:10:00", 1, 3499.90),
    (11, 11, "2026-04-12", "17:20:00", "2026-04-12 17:20:00", 5, 2250.00),
    (12, 4, "2026-04-19", "12:25:00", "2026-04-19 12:25:00", 1, 389.90),
    (13, 6, "2026-05-02", "08:30:00", "2026-05-02 08:30:00", 1, 1299.90),
    (14, 9, "2026-05-09", "16:15:00", "2026-05-09 16:15:00", 10, 399.00),
    (15, 2, "2026-05-20", "11:50:00", None, 3, 227.70),
    (16, 5, "2026-06-01", "09:40:00", "2026-06-01 09:40:00", 2, 1798.00),
    (18, 3, "2026-06-10", "13:00:00", "2026-06-10 13:00:00", 2, 599.80),
    (19, 11, "2026-06-18", "18:00:00", "2026-06-18 18:00:00", 2, 900.00),
    (20, 7, "2026-06-24", "08:10:00", "2026-06-24 08:10:00", 1, 199.99),
    (1, 8, "2026-07-03", "14:20:00", "2026-07-03 14:20:00", 1, 1590.00),
    (3, 5, "2026-07-11", "10:55:00", "2026-07-11 10:55:00", 1, 899.00),
    (5, 1, "2026-07-21", "16:30:00", "2026-07-21 16:30:00", 2, 6999.80),
    (8, 6, "2026-08-05", "12:45:00", "2026-08-05 12:45:00", 1, 1299.90),
    (10, 2, "2026-08-17", "09:35:00", "2026-08-17 09:35:00", 6, 455.40),
    (13, 3, "2026-08-25", "15:05:00", "2026-08-25 15:05:00", 4, 1199.60),
    (17, 1, "2026-09-04", "10:20:00", "2026-09-04 10:20:00", 1, 3499.90),
    (19, 9, "2026-09-12", "14:10:00", "2026-09-12 14:10:00", None, None),
    (20, 4, "2026-09-20", "11:15:00", "2026-09-20 11:15:00", 3, 1169.70),
    (16, 11, "2026-10-02", "16:50:00", "2026-10-02 16:50:00", 2, 900.00),
    (18, 12, "2026-10-18", "09:25:00", "2026-10-18 09:25:00", 5, 449.50),
]

# (venda_id, data_status, status)
STATUS_VENDAS_AULA = [
    (1, "2025-11-18", "PENDENTE"),
    (1, "2025-11-19", "PAGO"),
    (1, "2025-11-23", "ENTREGUE"),
    (2, "2025-12-04", "ENTREGUE"),
    (3, "2026-01-10", "PAGO"),
    (3, "2026-01-14", "ENTREGUE"),
    (4, "2026-01-19", "CANCELADO"),
    (5, "2026-02-03", "PAGO"),
    (5, "2026-02-08", "ENTREGUE"),
    (6, "2026-02-14", "PENDENTE"),
    (7, "2026-03-05", "ENTREGUE"),
    (8, "2026-03-10", "PAGO"),
    (8, "2026-03-14", "ENTREGUE"),
    (9, "2026-03-26", "ENTREGUE"),
    (10, "2026-04-09", "ENTREGUE"),
    (11, "2026-04-14", "ENVIADO"),
    (12, "2026-04-23", "ENTREGUE"),
    (13, "2026-05-02", "pago"),  # minúsculas de propósito: exercício de padronização
    (13, "2026-05-07", "entregue"),
    (14, "2026-05-10", "CANCELADO"),
    (15, "2026-05-20", "PENDENTE"),
    (16, "2026-06-05", "ENTREGUE"),
    (17, "2026-06-13", "ENTREGUE"),
    (18, "2026-06-22", "ENTREGUE "),  # espaço no fim de propósito (TRIM)
    (19, "2026-06-24", "PAGO"),
    (20, "2026-07-07", "ENTREGUE"),
    (21, "2026-07-15", "ENTREGUE"),
    (22, "2026-07-26", "ENTREGUE"),
    (23, "2026-08-05", "PENDENTE"),
    (24, "2026-08-19", "ENTREGUE"),
    (25, "2026-08-29", "ENTREGUE"),
    (26, "2026-09-06", "ENVIADO"),
    (27, "2026-09-13", "PENDENTE"),
    (28, "2026-09-21", None),  # status nulo de propósito (IS NULL)
    (29, None, "PAGO"),  # data nula de propósito
]


# ---------------------------------------------------------------------------
# Camada 2 — volume gerado
# ---------------------------------------------------------------------------

# A semente é o "baralho devolvido na mesma ordem": com o mesmo número, o Python
# sorteia exatamente a mesma sequência em toda execução. Sem isso, cada rodada
# traria dados diferentes e nenhum relatório poderia ser comparado com o anterior.
SEMENTE = int(os.getenv("SEMENTE_ALEATORIA") or "42")

# Catálogo extra de produtos: preço fixo aqui, porque o valor_total das vendas
# geradas é calculado a partir dele (preço × quantidade).
PRODUTOS_EXTRA = [
    ("Placa de Vídeo 8GB", 2199.00),
    ("Memória RAM 16GB", 349.90),
    ("Fonte 650W", 429.00),
    ("Gabinete Mid Tower", 319.90),
    ("Processador 6 Núcleos", 1149.00),
    ("Placa-Mãe B550", 799.00),
    ("Cooler para CPU", 129.90),
    ("Mousepad Grande", 49.90),
    ("Hub USB 4 Portas", 89.90),
    ("Roteador Wi-Fi 6", 549.00),
    ("Notebook 14 Polegadas", 2999.00),
    ("Tablet 10 Polegadas", 1899.00),
    ("Caixa de Som Bluetooth", 259.90),
    ("Microfone Condensador", 479.00),
    ("Ring Light 12 Polegadas", 169.90),
    ("Suporte para Monitor", 219.00),
    ("Cadeira Gamer", 1499.00),
    ("Switch 8 Portas", 189.90),
]

NOMES = [
    "Alice", "Breno", "Camila", "Daniel", "Eduarda", "Felipe",
    "Gabriela", "Henrique", "Isabela", "João", "Karina", "Leandro",
    "Manuela", "Nelson", "Olívia", "Paulo", "Queila", "Renato",
    "Sandra", "Tomás", "Ursula", "Vinícius", "Wagner", "Yara",
]

SOBRENOMES = [
    "Albuquerque", "Barbosa", "Cardoso", "Duarte", "Esteves", "Fonseca",
    "Gonçalves", "Henriques", "Ibiapina", "Justino", "Klein", "Lacerda",
]

# (cidade, estado) — o estado em minúsculas em um caso é proposital, como na aula.
CIDADES = [
    ("Joinville", "SC"), ("Blumenau", "SC"), ("Florianópolis", "SC"),
    ("Chapecó", "SC"), ("Itajaí", "SC"), ("Curitiba", "PR"),
    ("Londrina", "PR"), ("São Paulo", "SP"), ("Santos", "SP"),
    ("Campinas", "SP"), ("Belo Horizonte", "MG"), ("Uberlândia", "MG"),
    ("Porto Alegre", "RS"), ("Caxias do Sul", "RS"), ("Recife", "PE"),
    ("Salvador", "BA"), ("Fortaleza", "CE"), ("Goiânia", "GO"),
]

OBSERVACOES = [None, None, None, "Cliente frequente", "Cliente empresarial"]

# Primeiro dia considerado nas datas geradas; a partir dele o sorteio soma dias.
DATA_INICIAL = date(2025, 9, 1)

# Preço de cada produto pelo id (posição na lista): 1 = primeiro da aula, 13 em
# diante = catálogo extra. É o "tabelamento" usado para calcular o valor da venda.
PRECOS = {
    identificador: preco
    for identificador, (_, preco) in enumerate(PRODUTOS_AULA + PRODUTOS_EXTRA, start=1)
}


def sem_acento(texto: str) -> str:
    """Devolve o texto sem acentos ("Júlia" vira "Julia").

    Existe porque e-mail com acento é endereço inválido na prática. A normalização
    NFKD separa a letra do acento ("é" vira "e" + acento) e o ``encode("ascii")``
    descarta o acento, deixando só a letra.
    """
    decomposto = unicodedata.normalize("NFKD", texto)
    return decomposto.encode("ascii", "ignore").decode("ascii")


def gerar_clientes(quantidade: int, primeiro_id: int) -> list:
    """Cria clientes realistas, sem repetir e-mail (a tabela tem índice UNIQUE).

    ``primeiro_id`` entra no fim do e-mail (ex.: ``ana.martins21@exemplo.com``):
    é o truque para garantir unicidade sem precisar conferir a lista inteira.
    Devolve tuplas no mesmo formato de ``CLIENTES_AULA``.
    """
    gerador = random.Random(SEMENTE + 1)
    clientes = []
    for indice in range(quantidade):
        nome = (
            f"{NOMES[indice % len(NOMES)]} "
            f"{SOBRENOMES[(indice * 5) % len(SOBRENOMES)]}"
        )
        numero = primeiro_id + indice
        apelido = sem_acento(nome).lower().replace(" ", ".")
        email = f"{apelido}{numero}@exemplo.com"
        cidade, estado = gerador.choice(CIDADES)

        # Uma em cada vinte fichas fica sem idade, como acontece no cadastro real
        # (e como na aula, que já tem cliente sem idade).
        idade = None if gerador.random() < 0.05 else gerador.randint(18, 70)

        cadastro = DATA_INICIAL + timedelta(days=gerador.randint(0, 445))
        clientes.append(
            (nome, email, cidade, estado, idade, gerador.choice(OBSERVACOES), cadastro)
        )
    return clientes


def gerar_vendas(quantidade: int, total_clientes: int, primeiro_venda_id: int) -> list:
    """Cria vendas com preço coerente: ``valor_total = preço do produto × quantidade``.

    A coerência importa porque os exercícios conferem soma e média; venda com valor
    inventado faria a conta do aluno "não fechar". Alguns casos sem quantidade ou sem
    data de registro repetem os defeitos da base da aula.
    """
    gerador = random.Random(SEMENTE + 2)
    vendas = []
    for _ in range(quantidade):
        cliente_id = gerador.randint(1, total_clientes)
        produto_id = gerador.randint(1, len(PRECOS))
        dia = DATA_INICIAL + timedelta(days=gerador.randint(60, 445))
        hora = time(gerador.randint(8, 20), gerador.randint(0, 59))
        quantidade_itens = gerador.randint(1, 6)
        valor_total = round(PRECOS[produto_id] * quantidade_itens, 2)

        # Venda sem quantidade é o defeito que quebra média sem COALESCE.
        if gerador.random() < 0.02:
            quantidade_itens, valor_total = None, None

        # "Carimbo" de quando a linha entrou no sistema; às vezes falhou (NULL).
        registro = datetime.combine(dia, hora)
        if gerador.random() < 0.05:
            registro = None

        vendas.append(
            (cliente_id, produto_id, dia, hora, registro, quantidade_itens, valor_total)
        )
    return vendas


def gerar_status(vendas: list, primeiro_venda_id: int) -> list:
    """Monta o histórico de status de cada venda gerada, seguindo o "roteiro" real.

    Analogia: o status é o carimbo do correio — a encomenda ganha um carimbo a cada
    etapa (postada, paga, enviada, entregue), sempre em datas crescentes. Aqui o
    sorteio decide até que etapa a venda chegou; algumas não têm carimbo nenhum e
    outras são canceladas no meio.
    """
    gerador = random.Random(SEMENTE + 3)
    historico = []
    for deslocamento, venda in enumerate(vendas):
        venda_id = primeiro_venda_id + deslocamento
        data_venda = venda[2]
        sorteio = gerador.random()

        # 6% das vendas ficam sem histórico (exercício de LEFT JOIN / IS NULL).
        if sorteio < 0.06:
            continue

        historico.append((venda_id, data_venda, "PENDENTE"))

        # 6% são canceladas logo depois do pedido e param por aí.
        if sorteio < 0.12:
            dias = gerador.randint(1, 3)
            historico.append((venda_id, data_venda + timedelta(days=dias), "CANCELADO"))
            continue

        dias = gerador.randint(1, 3)
        historico.append((venda_id, data_venda + timedelta(days=dias), "PAGO"))

        # 23% seguem pagas, mas ainda não saíram do estoque.
        if sorteio < 0.35:
            continue

        dias = gerador.randint(4, 8)
        historico.append((venda_id, data_venda + timedelta(days=dias), "ENVIADO"))

        # 20% já saíram, mas ainda não há confirmação de entrega.
        if sorteio < 0.55:
            continue

        dias = gerador.randint(9, 20)
        historico.append((venda_id, data_venda + timedelta(days=dias), "ENTREGUE"))
    return historico


# As listas finais juntam aula + volume. `main()` insere nesta ordem, então os ids
# gerados seguem logo depois dos ids da aula (31 em diante para vendas etc.).
CLIENTES = CLIENTES_AULA + gerar_clientes(60, primeiro_id=len(CLIENTES_AULA) + 1)
PRODUTOS = PRODUTOS_AULA + PRODUTOS_EXTRA
VENDAS_EXTRA = gerar_vendas(
    200, total_clientes=len(CLIENTES), primeiro_venda_id=len(VENDAS_AULA) + 1
)
VENDAS = VENDAS_AULA + VENDAS_EXTRA
STATUS_VENDAS = STATUS_VENDAS_AULA + gerar_status(
    VENDAS_EXTRA, primeiro_venda_id=len(VENDAS_AULA) + 1
)


def main() -> None:
    conexao = config.conectar()
    try:
        # `with conexao:` = tudo ou nada: se um INSERT falhar, nada é gravado.
        with conexao:
            with conexao.cursor() as cursor:
                # CASCADE porque as tabelas se referenciam; RESTART IDENTITY
                # devolve os SERIAL ao 1, mantendo os ids iguais aos da aula.
                cursor.execute(
                    "TRUNCATE status_vendas, vendas, produtos, clientes "
                    "RESTART IDENTITY CASCADE"
                )

                # `%s` é o marcador do driver: ele formata e escapa cada valor
                # (None vira NULL), o que evita erro de aspas e injeção de SQL.
                cursor.executemany(
                    "INSERT INTO clientes "
                    "(cliente, email, cidade, estado, idade, observacoes, data_cadastro) "
                    "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    CLIENTES,
                )
                cursor.executemany(
                    "INSERT INTO produtos (produto, preco) VALUES (%s, %s)",
                    PRODUTOS,
                )
                cursor.executemany(
                    "INSERT INTO vendas (cliente_id, produto_id, data_venda, hora_venda, "
                    "data_hora_registro, quantidade, valor_total) "
                    "VALUES (%s, %s, %s, %s, %s, %s, %s)",
                    VENDAS,
                )
                cursor.executemany(
                    "INSERT INTO status_vendas (venda_id, data_status, status) "
                    "VALUES (%s, %s, %s)",
                    STATUS_VENDAS,
                )

        with conexao.cursor() as cursor:
            resumo = (
                ("clientes", len(CLIENTES_AULA), len(CLIENTES)),
                ("produtos", len(PRODUTOS_AULA), len(PRODUTOS)),
                ("vendas", len(VENDAS_AULA), len(VENDAS)),
                ("status_vendas", len(STATUS_VENDAS_AULA), len(STATUS_VENDAS)),
            )
            for tabela, da_aula, esperado in resumo:
                cursor.execute(f"SELECT count(*) FROM {tabela}")
                total = cursor.fetchone()[0]
                print(
                    f"{tabela}: {total} linha(s) = {da_aula} da aula "
                    f"+ {esperado - da_aula} gerada(s)"
                )
                if total != esperado:
                    print(f"  ATENÇÃO: esperado {esperado}, encontrado {total}")
    finally:
        conexao.close()


if __name__ == "__main__":
    main()
