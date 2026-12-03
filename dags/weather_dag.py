from datetime import datetime, timedelta
from pathlib import Path
import os
import sys

from airflow.sdk import dag, task
from dotenv import load_dotenv

sys.path.insert(0, "/opt/airflow/src")

from extract_data import extract_weather_data
from transform_data import data_transformation
from load_data import load_weather_data

env_path = Path(__file__).resolve().parent.parent / "config" / ".env"
load_dotenv(env_path)

API_KEY = os.getenv("API_KEY")
url = f"https://api.openweathermap.org/data/2.5/weather?q=Luanda&appid={API_KEY}&units=metric"


@dag(
    dag_id="weather_pipeline",
    default_args={
        "owner": "airflow",
        "depends_on_past": False,
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    description="Pipeline ETL Dados Climaticos Provincia Luanda",
    schedule="0 * * * *",
    start_date=datetime(2026, 11, 27),
    catchup=False,
)
def weather_pipeline():

    @task
    def extract():
        return extract_weather_data(url)

    @task
    def transform(raw_data=None):
        if not raw_data:
            raise ValueError("Nenhum dado foi retornado pela task extract.")

        return data_transformation(raw_data)

    @task
    def load(df):
        if df is None or df.empty:
            raise ValueError("Nenhum dado foi retornado pela task transform.")
        load_weather_data("sp_weather", df)

    raw = extract()
    transformed = transform(raw)
    load(transformed)


weather_pipeline()