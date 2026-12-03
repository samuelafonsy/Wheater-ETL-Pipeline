from sqlalchemy import create_engine
from urllib.parse import quote_plus
import os
from pathlib import Path
import pandas as pd
from dotenv import load_dotenv
import logging

# Configuração do logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Configuração carregada pelo módulo
env_path = Path(__file__).resolve().parent.parent / "config" / ".env"
load_dotenv(env_path)

user = (os.getenv("DB_USER") or os.getenv("user") or "weather").strip()
password = (os.getenv("DB_PASSWORD") or os.getenv("password") or "weather123").strip()
database = (os.getenv("DB_DATABASE") or os.getenv("database") or "weather_db").strip()
host = (os.getenv("DB_HOST") or "weather-postgres").strip()
port = (os.getenv("DB_PORT") or "5432").strip()


def get_engine():
    if not all((user, password, database, host, port)):
        raise ValueError("Configuração incompleta do PostgreSQL. Verifique DB_USER, DB_PASSWORD, DB_DATABASE, DB_HOST e DB_PORT.")

    logging.info(f"Conectando ao host {host} na base de dados {database}.")
    return create_engine(
        f"postgresql+psycopg2://{quote_plus(user)}:{quote_plus(password)}@{host}:{port}/{database}"
    )


def load_weather_data(table_name: str, df: pd.DataFrame):
    """Carrega o DataFrame para uma tabela no PostgreSQL."""
    engine = get_engine()
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False,
    )
    logging.info(f"Dados carregados com sucesso na tabela {table_name}.")

    query = pd.read_sql(f"SELECT * FROM {table_name}", con=engine)
    return query