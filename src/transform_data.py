import pandas as pd
from pathlib import Path
import json
import logging

# Configuração do logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)

path_name = Path(__file__).parent.parent / "data" / "weather_data.json"

# 1. Corrigido 'icon' para 'weather_icon'
columns_name_to_drop = ["weather", "weather_icon", "sys.type"]

# 2. Corrigidos os nomes com '_' da API OpenWeather
columns_name_to_remane = {
    "base": "base",
    "visibility": "visibility",
    "dt": "datatime",
    "timezone": "timezone",
    "id": "city_id",
    "name": "city_name",
    "cod": "code",
    "coord.lon": "longitude",
    "coord.lat": "latitude",
    "main.temp": "temperature",
    "main.feels_like": "feels_like",
    "main.temp_min": "temp_min",
    "main.temp_max": "temp_max",
    "main.pressure": "pressure",
    "main.humidity": "humidity",
    "main.sea_level": "sea_level",
    "main.grnd_level": "grnd_level",
    "wind.speed": "wind_speed",
    "wind.deg": "wind_deg",
    "clouds.all": "clouds",
    "sys.id": "sys_id",
    "sys.country": "country",
    "sys.sunrise": "sunrise",
    "sys.sunset": "sunset",
}

columns_name_to_normalize_datatime = ["datatime", "sunrise", "sunset"]


def create_dataframe(path_name: Path) -> pd.DataFrame:
    logging.info("Criando o Dataframe do arquivo Json")

    if not path_name.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {path_name}")

    with open(path_name) as f:
        data = json.load(f)

    df = pd.json_normalize(data)
    logging.info(f"\n Dataframe criado com sucesso com {len(df)} linhas")
    return df


def normalize_weather_columns(df: pd.DataFrame) -> pd.DataFrame:
    df_weather = pd.json_normalize(df["weather"].apply(lambda x: x[0]))

    df_weather = df_weather.rename(
        columns={
            "id": "weather_id",
            "main": "weather_main",
            "description": "weather_description",
            "icon": "weather_icon",
        }
    )
    df = pd.concat([df, df_weather], axis=1)
    logging.info(f"\n Coluna Weather Normalizada - {len(df.columns)} colunas")
    return df


def drop_columns(df: pd.DataFrame, columns_name: list[str]) -> pd.DataFrame:
    logging.info(f"\n Removendo colunas: {columns_name}")
    # errors="ignore" evita falhas caso alguma coluna opcional não venha na API
    df = df.drop(columns=columns_name, errors="ignore")
    logging.info(f"\n Colunas Removidas: {columns_name}")
    return df


def rename_columns(df: pd.DataFrame, columns_name: dict[str, str]) -> pd.DataFrame:
    logging.info(f"\n Renomeando as colunas ({len(columns_name)} colunas mapeadas)")
    df = df.rename(columns=columns_name)
    logging.info("Colunas renomeadas")
    return df


def normalize_datatime_columns(df: pd.DataFrame, columns_name: list[str]) -> pd.DataFrame:
    logging.info("Convertendo colunas para Datetime")
    for name in columns_name:
        # 3. Corrigido fuso horário para Africa/Luanda
        df[name] = pd.to_datetime(df[name], unit="s", utc=True).dt.tz_convert("Africa/Luanda")
    
    # 4. Return movido para fora do loop for
    logging.info("Colunas convertidas para Datetime")
    return df


def data_transformation(raw_data: dict | None = None) -> pd.DataFrame:
    logging.info("Iniciando transformação dos dados meteorológicos.")

    if raw_data:
        df = pd.json_normalize(raw_data)
        logging.info("\n Dataframe criado a partir dos dados retornados pela API")
    else:
        df = create_dataframe(path_name)

    df = normalize_weather_columns(df)
    df = drop_columns(df, columns_name_to_drop)
    df = rename_columns(df, columns_name_to_remane)
    df = normalize_datatime_columns(df, columns_name_to_normalize_datatime)

    logging.info("Transformação concluída com sucesso.")
    return df
