import os
import json
import logging
from pathlib import Path

import requests
from dotenv import load_dotenv

# Carrega as variáveis do arquivo de ambiente local
env_path = Path(__file__).resolve().parent.parent / "config" / ".env"
load_dotenv(env_path)

# Configuração do logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

API_KEY = os.getenv("API_KEY")

lat = -8.8383  # Coordenadas de Luanda
lon = 13.2344

# Endpoint da API OpenWeather para a cidade de Luanda
url = f"https://api.openweathermap.org/data/2.5/weather?q=Luanda&appid={API_KEY}&units=metric"


def extract_weather_data(url: str) -> dict:
    if not API_KEY:
        logging.error("A variável API_KEY não está definida no arquivo .env.")
        return {}

    response = requests.get(url, timeout=30)
    data = response.json()

    if response.status_code != 200:
        logging.error(f"Falha na requisição. Código de status: {response.status_code}")
        logging.error(f"Detalhes do erro: {data}")
        return {}

    if not data:
        logging.warning("Nenhum dado foi retornado pela API.")
        return {}

    # Define o caminho do arquivo JSON para armazenar a resposta crua
    output_path = Path("data/weather_data.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

    logging.info(f"Dados salvos com sucesso em {output_path}")
    return data
