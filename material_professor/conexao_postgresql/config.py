import os

DB_CONFIG = {
    "host": "localhost",
    "database": "postgres", #banco nativo
    "user": "postgres",
    # Divergência da cópia: a senha literal foi removida para não versionar
    # segredo. Defina DB_SENHA no .env ou na variável de ambiente do Windows.
    "password": os.getenv("DB_SENHA", ""),
    "port": "5432"
}