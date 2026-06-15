from pathlib import Path
from urllib.parse import urlencode

import pandas as pd
import requests

from src.config import DATASET_FILE, DATASET_URL, SELECTED_COLUMNS


def build_download_url(record_limit: int) -> str:
    query_parameters = {
        "$limit": record_limit,
        "$select": ",".join(SELECTED_COLUMNS),
        "$where": (
            "fecha_de_inicio_del_contrato IS NOT NULL "
            "AND fecha_de_fin_del_contrato IS NOT NULL"
        ),
        "$order": "fecha_de_inicio_del_contrato DESC",
    }
    return f"{DATASET_URL}?{urlencode(query_parameters)}"


def download_dataset(record_limit: int) -> Path:
    DATASET_FILE.parent.mkdir(parents=True, exist_ok=True)
    download_url = build_download_url(record_limit)

    try:
        response = requests.get(download_url, timeout=90)
        response.raise_for_status()
    except requests.RequestException as error:
        raise RuntimeError(f"Could not download the dataset: {error}") from error

    DATASET_FILE.write_bytes(response.content)
    return DATASET_FILE


def load_dataset(dataset_path: Path = DATASET_FILE) -> pd.DataFrame:
    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset file not found at {dataset_path}. Run `python main.py download` first."
        )

    try:
        return pd.read_csv(dataset_path, low_memory=False)
    except pd.errors.ParserError as error:
        raise RuntimeError(f"Could not parse the dataset file: {error}") from error
