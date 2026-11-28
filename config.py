"""Configuração do PostgreSQL e o atalho ``conectar()`` usado pelos outros scripts.

Por que existe: em vez de cada script repetir endereço, usuário e senha do banco,
tudo fica neste único lugar. Se o servidor mudar de máquina ou de senha, muda aqui
e todos os scripts passam a usar o valor novo.

De onde vêm os valores, nesta ordem de prioridade:

1. variável de ambiente do Windows (ex.: ``DB_SENHA``) — sobrevive a apagar o projeto;
2. arquivo ``.env`` na raiz do projeto — cômodo, e fica fora do git;
3. o padrão escrito aqui embaixo (localhost, porta 5432, usuário ``postgres``).

Analogia: este arquivo é a "agenda de contatos" do projeto. Os outros scripts
telefonam para o banco usando o número guardado aqui, sem precisar decorar nada.

A senha nunca é impressa nem escrita em log: ela só é entregue ao driver.
"""

import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

RAIZ_DO_PROJETO = Path(__file__).resolve().parent

# `load_dotenv` NÃO sobrescreve variável que já exista no ambiente do Windows:
# a variável do usuário manda, e o .env é só o plano B.
load_dotenv(RAIZ_DO_PROJETO / ".env")

# `or "padrão"` em vez de `getenv(nome, "padrão")`: no .env uma linha como
# `DB_SENHA=` existe e vale vazio; sem o `or`, o vazio venceria o padrão.
SERVIDOR = os.getenv("DB_HOST") or "localhost"
PORTA = int(os.getenv("DB_PORTA") or "5432")
USUARIO = os.getenv("DB_USUARIO") or "postgres"
SENHA = os.getenv("DB_SENHA") or ""
BANCO = os.getenv("DB_NOME") or "sctec_estudos"

# Banco do pipeline avançado (aulas de ETL). Usuário e senha são os mesmos do
# BANCO acima; muda só o nome, porque as tabelas raw_*/silver_* não têm nada a
# ver com clientes/vendas e ficam separadas, como o professor organizou.
BANCO_PIPELINE = os.getenv("DB_NOME_PIPELINE") or "sctec_pipeline"


def conectar(banco=None) -> "psycopg2.extensions.connection":
    """Abre e devolve uma conexão com o PostgreSQL.

    ``banco`` é o nome do banco de dados; se ficar vazio, usa o banco do projeto
    (``config.BANCO``). Para criar o banco é preciso antes conversar com o banco
    ``postgres``, que todo servidor já tem de fábrica — é o "saguão de entrada".

    Devolve a conexão aberta; quem chama é responsável por fechá-la com
    ``conexao.close()``. Se não der para conectar, encerra o programa com uma
    explicação em português em vez de um erro técnico difícil de ler.
    """
    nome_do_banco = banco or BANCO
    try:
        return psycopg2.connect(
            host=SERVIDOR,
            port=PORTA,
            user=USUARIO,
            password=SENHA or None,
            dbname=nome_do_banco,
            connect_timeout=5,
            # Sem isto, acentos chegam embaralhados ao banco (e voltam piores).
            client_encoding="UTF8",
        )
    except Exception as erro:  # noqa: BLE001 - qualquer falha vira mensagem clara
        raise SystemExit(explicar_falha(erro, nome_do_banco))


def explicar_falha(erro: Exception, banco: str) -> str:
    """Traduz o erro do driver para "o que aconteceu, por quê e o que fazer agora".

    Armadilha do Windows: quando o PostgreSQL responde em português, a mensagem
    vem no formato cp1252 e o psycopg2 estoura ``UnicodeDecodeError`` antes de
    virar ``OperationalError``. Nesse caso os bytes crus ainda estão dentro do
    erro (``erro.object``) e são decodificados aqui, para não perder a pista.
    """
    if isinstance(erro, UnicodeDecodeError):
        texto = erro.object.decode("cp1252", "replace")
    else:
        texto = str(erro)

    pista = texto.lower()
    if "senha" in pista or "password" in pista or "autentica" in pista:
        return (
            "O PostgreSQL recusou a senha do usuário "
            f"'{USUARIO}'.\n"
            "Como resolver: coloque no arquivo .env a linha  DB_SENHA=sua_senha\n"
            "ou defina a variável de ambiente do Windows DB_SENHA. Depois rode de novo.\n"
            f"Detalhe do servidor: {texto.strip()}"
        )
    if "does not exist" in pista or "não existe" in pista:
        return (
            f"O banco '{banco}' ainda não existe.\n"
            "Como resolver: rode primeiro  python criar_banco.py\n"
            f"Detalhe do servidor: {texto.strip()}"
        )
    if "refused" in pista or "could not connect" in pista or "timeout" in pista:
        return (
            f"Não consegui alcançar o PostgreSQL em {SERVIDOR}:{PORTA}.\n"
            "O serviço está rodando? No Windows: services.msc > postgresql-x64 > Iniciar.\n"
            f"Detalhe técnico: {texto.strip()}"
        )
    return f"Falha ao conectar em {SERVIDOR}:{PORTA} (banco '{banco}').\nDetalhe: {texto.strip()}"
