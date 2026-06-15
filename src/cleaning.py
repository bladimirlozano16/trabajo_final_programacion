import pandas as pd

from src.config import DATE_COLUMNS, NUMERIC_COLUMNS


def normalize_text_columns(dataframe: pd.DataFrame) -> pd.DataFrame:
    cleaned_dataframe = dataframe.copy()
    text_columns = cleaned_dataframe.select_dtypes(include="object").columns

    for column in text_columns:
        cleaned_dataframe[column] = (
            cleaned_dataframe[column]
            .astype("string")
            .str.strip()
            .str.replace(r"\s+", " ", regex=True)
        )
        cleaned_dataframe[column] = cleaned_dataframe[column].replace(
            {"": pd.NA, "nan": pd.NA, "None": pd.NA}
        )

    return cleaned_dataframe


def convert_numeric_columns(dataframe: pd.DataFrame) -> pd.DataFrame:
    cleaned_dataframe = dataframe.copy()

    for column in NUMERIC_COLUMNS:
        if column in cleaned_dataframe.columns:
            cleaned_dataframe[column] = pd.to_numeric(
                cleaned_dataframe[column], errors="coerce"
            )

    return cleaned_dataframe


def convert_date_columns(dataframe: pd.DataFrame) -> pd.DataFrame:
    cleaned_dataframe = dataframe.copy()

    for column in DATE_COLUMNS:
        if column in cleaned_dataframe.columns:
            cleaned_dataframe[column] = pd.to_datetime(
                cleaned_dataframe[column], errors="coerce"
            )

    return cleaned_dataframe


def remove_duplicate_contracts(dataframe: pd.DataFrame) -> pd.DataFrame:
    if "id_contrato" not in dataframe.columns:
        return dataframe.copy()

    return dataframe.drop_duplicates(subset=["id_contrato"]).reset_index(drop=True)


def remove_invalid_contract_values(dataframe: pd.DataFrame) -> pd.DataFrame:
    cleaned_dataframe = dataframe.copy()

    if "valor_del_contrato" in cleaned_dataframe.columns:
        cleaned_dataframe = cleaned_dataframe[
            cleaned_dataframe["valor_del_contrato"].isna()
            | (cleaned_dataframe["valor_del_contrato"] >= 0)
        ]

    return cleaned_dataframe.reset_index(drop=True)


def clean_dataset(dataframe: pd.DataFrame) -> pd.DataFrame:
    cleaned_dataframe = normalize_text_columns(dataframe)
    cleaned_dataframe = convert_numeric_columns(cleaned_dataframe)
    cleaned_dataframe = convert_date_columns(cleaned_dataframe)
    cleaned_dataframe = remove_duplicate_contracts(cleaned_dataframe)
    cleaned_dataframe = remove_invalid_contract_values(cleaned_dataframe)
    return cleaned_dataframe
