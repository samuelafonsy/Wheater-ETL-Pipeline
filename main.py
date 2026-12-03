"""
from src.extract_data import extract_weather_data
from src.transform_data import data_transformation
from src.load_data import load_weather_data
import os
from pathlib import Path
from dotenv import load_dotenv
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

env_path = Path(__file__).resolve().parent / "config" / ".env"
load_dotenv(env_path)

API_KEY = os.getenv("API_KEY")
url = f"https://api.openweathermap.org/data/2.5/weather?q=Luanda&appid={API_KEY}&units=metric"
table_name = "sp_weather"


def pipeline():
    try:
        logging.info("Iniciando pipeline de extração do clima.")
        extract_weather_data(url)

        logging.info("Transformando os dados meteorológicos.")
        df = data_transformation()

        logging.info("Carregando os dados no PostgreSQL.")
        load_weather_data(table_name, df)

        logging.info("Pipeline finalizado com sucesso.")
    except Exception:
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    pipeline()
"""