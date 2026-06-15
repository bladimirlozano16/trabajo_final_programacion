import pandas as pd

from src.cleaning import clean_dataset
from src.config import OUTPUTS_DIR
from src.data_loading import load_dataset
from src.features import add_derived_columns
from src.table_outputs import save_visualization_tables
from src.visualization import create_visualizations


def build_structure_summary(dataframe: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame(
        {
            "column_name": dataframe.columns,
            "data_type": [str(dataframe[column].dtype) for column in dataframe.columns],
            "non_null_count": [dataframe[column].notna().sum() for column in dataframe.columns],
            "null_count": [dataframe[column].isna().sum() for column in dataframe.columns],
            "unique_count": [dataframe[column].nunique(dropna=True) for column in dataframe.columns],
        }
    )


def build_missing_values_summary(dataframe: pd.DataFrame) -> pd.DataFrame:
    missing_summary = pd.DataFrame(
        {
            "column_name": dataframe.columns,
            "missing_count": dataframe.isna().sum().values,
            "missing_percentage": (dataframe.isna().mean().values * 100).round(2),
        }
    )
    return missing_summary.sort_values("missing_percentage", ascending=False)


def build_group_analysis(dataframe: pd.DataFrame) -> pd.DataFrame:
    return (
        dataframe.groupby(["departamento", "sector"], dropna=True)
        .agg(
            contract_count=("id_contrato", "count"),
            total_contract_value=("valor_del_contrato", "sum"),
            median_contract_value=("valor_del_contrato", "median"),
            median_duration_days=("contract_duration_days", "median"),
            median_payment_progress=("payment_progress_ratio", "median"),
        )
        .reset_index()
        .sort_values("total_contract_value", ascending=False)
    )


def build_data_quality_actions(
    raw_dataframe: pd.DataFrame,
    cleaned_dataframe: pd.DataFrame,
    enriched_dataframe: pd.DataFrame,
) -> pd.DataFrame:
    duplicate_contract_count = 0
    if "id_contrato" in raw_dataframe.columns:
        duplicate_contract_count = raw_dataframe.duplicated(subset=["id_contrato"]).sum()

    invalid_contract_value_count = 0
    if "valor_del_contrato" in raw_dataframe.columns:
        raw_contract_values = pd.to_numeric(
            raw_dataframe["valor_del_contrato"], errors="coerce"
        )
        invalid_contract_value_count = (
            raw_contract_values.notna() & (raw_contract_values < 0)
        ).sum()

    missing_payment_progress_count = 0
    if "payment_progress_ratio" in enriched_dataframe.columns:
        missing_payment_progress_count = enriched_dataframe[
            "payment_progress_ratio"
        ].isna().sum()

    invalid_duration_count = 0
    if "contract_duration_days" in enriched_dataframe.columns:
        invalid_duration_count = enriched_dataframe[
            "contract_duration_days"
        ].isna().sum()

    columns_with_missing_values = enriched_dataframe.isna().any().sum()

    return pd.DataFrame(
        [
            {
                "quality_problem": "Columns with missing values",
                "detected_records": int(columns_with_missing_values),
                "treatment": "Quantify missingness by column and keep missing values when they represent unavailable information.",
            },
            {
                "quality_problem": "Duplicate contract identifiers",
                "detected_records": int(duplicate_contract_count),
                "treatment": "Drop duplicate rows using id_contrato as the contract key.",
            },
            {
                "quality_problem": "Invalid negative contract values",
                "detected_records": int(invalid_contract_value_count),
                "treatment": "Remove records with negative valor_del_contrato.",
            },
            {
                "quality_problem": "Rows removed during cleaning",
                "detected_records": int(len(raw_dataframe) - len(cleaned_dataframe)),
                "treatment": "Compare raw and cleaned row counts after duplicate and invalid-value treatment.",
            },
            {
                "quality_problem": "Missing or non-computable payment progress",
                "detected_records": int(missing_payment_progress_count),
                "treatment": "Keep as missing when total contract value is zero or unavailable.",
            },
            {
                "quality_problem": "Invalid or non-computable contract duration",
                "detected_records": int(invalid_duration_count),
                "treatment": "Convert negative durations to missing after date conversion.",
            },
        ]
    )


def save_analysis_outputs(
    raw_dataframe: pd.DataFrame,
    cleaned_dataframe: pd.DataFrame,
    enriched_dataframe: pd.DataFrame,
) -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    build_structure_summary(enriched_dataframe).to_csv(
        OUTPUTS_DIR / "structure_summary.csv", index=False
    )
    build_missing_values_summary(enriched_dataframe).to_csv(
        OUTPUTS_DIR / "missing_values.csv", index=False
    )
    enriched_dataframe.describe(include="all").transpose().to_csv(
        OUTPUTS_DIR / "descriptive_summary.csv"
    )
    build_group_analysis(enriched_dataframe).to_csv(
        OUTPUTS_DIR / "group_analysis.csv", index=False
    )
    build_data_quality_actions(
        raw_dataframe, cleaned_dataframe, enriched_dataframe
    ).to_csv(OUTPUTS_DIR / "data_quality_actions.csv", index=False)
    save_visualization_tables(enriched_dataframe)


def run_analysis() -> pd.DataFrame:
    raw_dataframe = load_dataset()
    cleaned_dataframe = clean_dataset(raw_dataframe)
    enriched_dataframe = add_derived_columns(cleaned_dataframe)
    save_analysis_outputs(raw_dataframe, cleaned_dataframe, enriched_dataframe)
    create_visualizations(enriched_dataframe)
    return enriched_dataframe
