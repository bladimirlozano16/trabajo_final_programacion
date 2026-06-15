import matplotlib.pyplot as plt
import pandas as pd

from src.config import OUTPUTS_DIR


def format_cop(value: float) -> str:
    return f"${value:,.0f}".replace(",", ".")


def build_contract_value_by_department_table(dataframe: pd.DataFrame) -> pd.DataFrame:
    return (
        dataframe.groupby("departamento", dropna=True)
        .agg(
            contract_count=("id_contrato", "count"),
            total_contract_value=("valor_del_contrato", "sum"),
            median_contract_value=("valor_del_contrato", "median"),
            average_contract_value=("valor_del_contrato", "mean"),
        )
        .reset_index()
        .sort_values("total_contract_value", ascending=False)
        .head(10)
    )


def build_contract_value_by_modality_table(dataframe: pd.DataFrame) -> pd.DataFrame:
    plot_dataframe = dataframe.dropna(
        subset=["modalidad_de_contratacion", "valor_del_contrato"]
    ).copy()
    plot_dataframe = plot_dataframe[plot_dataframe["valor_del_contrato"] > 0]
    frequent_modalities = (
        plot_dataframe["modalidad_de_contratacion"].value_counts().head(6).index
    )
    plot_dataframe = plot_dataframe[
        plot_dataframe["modalidad_de_contratacion"].isin(frequent_modalities)
    ]

    return (
        plot_dataframe.groupby("modalidad_de_contratacion", dropna=True)
        .agg(
            contract_count=("id_contrato", "count"),
            minimum_contract_value=("valor_del_contrato", "min"),
            percentile_25_contract_value=(
                "valor_del_contrato",
                lambda series: series.quantile(0.25),
            ),
            median_contract_value=("valor_del_contrato", "median"),
            average_contract_value=("valor_del_contrato", "mean"),
            percentile_75_contract_value=(
                "valor_del_contrato",
                lambda series: series.quantile(0.75),
            ),
            maximum_contract_value=("valor_del_contrato", "max"),
        )
        .reset_index()
        .sort_values("contract_count", ascending=False)
    )


def build_contract_value_by_department_and_sector_table(
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    return (
        dataframe.groupby(["departamento", "sector"], dropna=True)
        .agg(
            contract_count=("id_contrato", "count"),
            total_contract_value=("valor_del_contrato", "sum"),
            median_contract_value=("valor_del_contrato", "median"),
            average_contract_value=("valor_del_contrato", "mean"),
        )
        .reset_index()
        .sort_values("total_contract_value", ascending=False)
        .head(20)
    )


def build_contract_value_fluctuation_by_modality_table(
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    plot_dataframe = dataframe.dropna(
        subset=[
            "contract_start_year",
            "modalidad_de_contratacion",
            "valor_del_contrato",
        ]
    ).copy()
    frequent_modalities = (
        plot_dataframe["modalidad_de_contratacion"].value_counts().head(6).index
    )
    plot_dataframe = plot_dataframe[
        plot_dataframe["modalidad_de_contratacion"].isin(frequent_modalities)
    ]

    fluctuation_table = (
        plot_dataframe.groupby(
            ["modalidad_de_contratacion", "contract_start_year"], dropna=True
        )
        .agg(
            contract_count=("id_contrato", "count"),
            median_contract_value=("valor_del_contrato", "median"),
        )
        .reset_index()
        .sort_values(["modalidad_de_contratacion", "contract_start_year"])
    )
    fluctuation_table["previous_median_contract_value"] = fluctuation_table.groupby(
        "modalidad_de_contratacion"
    )["median_contract_value"].shift(1)
    fluctuation_table["percentage_change"] = (
        (
            fluctuation_table["median_contract_value"]
            - fluctuation_table["previous_median_contract_value"]
        )
        / fluctuation_table["previous_median_contract_value"]
        * 100
    ).replace([float("inf"), float("-inf")], pd.NA)

    return fluctuation_table


def build_duration_payment_progress_by_status_table(
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    plot_dataframe = dataframe.dropna(
        subset=[
            "contract_duration_days",
            "estado_contrato",
            "payment_progress_ratio",
            "valor_del_contrato",
        ]
    ).copy()
    frequent_statuses = plot_dataframe["estado_contrato"].value_counts().head(8).index
    plot_dataframe = plot_dataframe[
        plot_dataframe["estado_contrato"].isin(frequent_statuses)
    ]

    return (
        plot_dataframe.groupby("estado_contrato", dropna=True)
        .agg(
            contract_count=("id_contrato", "count"),
            median_duration_days=("contract_duration_days", "median"),
            average_duration_days=("contract_duration_days", "mean"),
            median_payment_progress=("payment_progress_ratio", "median"),
            average_payment_progress=("payment_progress_ratio", "mean"),
            total_contract_value=("valor_del_contrato", "sum"),
            median_contract_value=("valor_del_contrato", "median"),
        )
        .reset_index()
        .sort_values("contract_count", ascending=False)
    )


def build_low_vs_high_contract_value_segments_table(
    dataframe: pd.DataFrame,
) -> pd.DataFrame:
    plot_dataframe = dataframe.dropna(
        subset=["valor_del_contrato", "contract_value_segment"]
    ).copy()

    return (
        plot_dataframe.groupby("contract_value_segment", observed=True)
        .agg(
            contract_count=("id_contrato", "count"),
            total_contract_value=("valor_del_contrato", "sum"),
            minimum_contract_value=("valor_del_contrato", "min"),
            median_contract_value=("valor_del_contrato", "median"),
            average_contract_value=("valor_del_contrato", "mean"),
            maximum_contract_value=("valor_del_contrato", "max"),
            median_duration_days=("contract_duration_days", "median"),
            median_payment_progress=("payment_progress_ratio", "median"),
        )
        .reset_index()
    )


def build_most_relevant_contracts_table(dataframe: pd.DataFrame) -> pd.DataFrame:
    required_columns = [
        "id_contrato",
        "nombre_entidad",
        "departamento",
        "sector",
        "modalidad_de_contratacion",
        "estado_contrato",
        "valor_del_contrato",
        "contract_duration_days",
        "payment_progress_ratio",
    ]
    available_columns = [
        column for column in required_columns if column in dataframe.columns
    ]
    relevant_contracts = dataframe.dropna(
        subset=[
            "id_contrato",
            "estado_contrato",
            "valor_del_contrato",
            "contract_duration_days",
            "payment_progress_ratio",
        ]
    ).copy()
    relevant_contracts = relevant_contracts[
        relevant_contracts["valor_del_contrato"] > 0
    ]

    relevant_contracts["contract_value_rank"] = relevant_contracts[
        "valor_del_contrato"
    ].rank(pct=True)
    relevant_contracts["duration_rank"] = relevant_contracts[
        "contract_duration_days"
    ].rank(pct=True)
    relevant_contracts["payment_progress_rank"] = relevant_contracts[
        "payment_progress_ratio"
    ].rank(pct=True)
    relevant_contracts["relevance_score"] = (
        relevant_contracts["contract_value_rank"] * 0.50
        + relevant_contracts["duration_rank"] * 0.30
        + relevant_contracts["payment_progress_rank"] * 0.20
    )

    relevant_contracts["payment_progress_percentage"] = (
        relevant_contracts["payment_progress_ratio"] * 100
    )
    final_columns = [
        column
        for column in [
            "id_contrato",
            "nombre_entidad",
            "departamento",
            "sector",
            "modalidad_de_contratacion",
            "estado_contrato",
            "contract_value",
            "duration_days",
            "payment_progress_percentage",
            "relevance_score",
        ]
        if column
        in {
            "contract_value",
            "duration_days",
            "payment_progress_percentage",
            "relevance_score",
        }
        or column in available_columns
    ]

    most_relevant_contracts = (
        relevant_contracts.sort_values("relevance_score", ascending=False)
        .head(20)
        .assign(relevance_score=lambda data: data["relevance_score"] * 100)
        .rename(
            columns={
                "valor_del_contrato": "contract_value",
                "contract_duration_days": "duration_days",
                "payment_progress_percentage": "payment_progress_percentage",
            }
        )[final_columns]
    )
    most_relevant_contracts["contract_value"] = most_relevant_contracts[
        "contract_value"
    ].apply(format_cop)

    return most_relevant_contracts


def save_dataframe_as_png(dataframe: pd.DataFrame, output_path, title: str) -> None:
    display_dataframe = dataframe.copy()

    for column in display_dataframe.columns:
        if pd.api.types.is_float_dtype(display_dataframe[column]):
            display_dataframe[column] = display_dataframe[column].round(2)
        if pd.api.types.is_object_dtype(display_dataframe[column]):
            display_dataframe[column] = display_dataframe[column].astype(str).str.slice(0, 38)
            display_dataframe[column] = display_dataframe[column].where(
                dataframe[column].astype(str).str.len() <= 38,
                display_dataframe[column] + "...",
            )

    row_count = len(display_dataframe)
    column_count = len(display_dataframe.columns)
    figure_width = max(14, column_count * 2.6)
    figure_height = max(3, row_count * 0.5 + 1.5)

    figure, axis = plt.subplots(figsize=(figure_width, figure_height))
    axis.axis("off")
    axis.set_title(title, fontsize=14, fontweight="bold", pad=18)

    table = axis.table(
        cellText=display_dataframe.astype(str).values,
        colLabels=display_dataframe.columns,
        cellLoc="center",
        loc="center",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(7)
    table.scale(1, 1.5)
    table.auto_set_column_width(col=list(range(column_count)))

    for (row, _), cell in table.get_celld().items():
        if row == 0:
            cell.set_text_props(weight="bold", color="white")
            cell.set_facecolor("#3b4a54")
        else:
            cell.set_facecolor("#f7f9fb" if row % 2 == 0 else "white")

    figure.tight_layout()
    figure.savefig(output_path, dpi=180, bbox_inches="tight")
    plt.close(figure)


def save_visualization_tables(dataframe: pd.DataFrame) -> None:
    visualization_tables = {
        "visualization_table_contract_value_by_department": (
            build_contract_value_by_department_table(dataframe),
            "Valor contratado por departamento",
        ),
        "visualization_table_contract_value_by_modality": (
            build_contract_value_by_modality_table(dataframe),
            "Distribucion del valor contractual por modalidad",
        ),
        "visualization_table_contract_value_by_department_and_sector": (
            build_contract_value_by_department_and_sector_table(dataframe),
            "Valor contratado por departamento y sector",
        ),
        "visualization_table_contract_value_fluctuation_by_modality": (
            build_contract_value_fluctuation_by_modality_table(dataframe),
            "Fluctuacion del valor contractual por modalidad",
        ),
        "visualization_table_duration_payment_progress_by_status": (
            build_duration_payment_progress_by_status_table(dataframe),
            "Duracion, estado contractual y avance de pago",
        ),
        "visualization_table_low_vs_high_contract_value_segments": (
            build_low_vs_high_contract_value_segments_table(dataframe),
            "Contratos por segmento de valor",
        ),
        "visualization_table_most_relevant_contracts": (
            build_most_relevant_contracts_table(dataframe),
            "Contratos mas relevantes por valor, duracion, estado y avance de pago",
        ),
    }

    for filename, (table, title) in visualization_tables.items():
        table.to_csv(OUTPUTS_DIR / f"{filename}.csv", index=False)
        save_dataframe_as_png(table, OUTPUTS_DIR / f"{filename}.png", title)
