import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import pandas as pd
import seaborn as sns

from src.config import OUTPUTS_DIR


def configure_plot_style() -> None:
    sns.set_theme(style="whitegrid", palette="Set2")


def format_cop_value(value: float, _: int) -> str:
    if value >= 1_000_000_000:
        return f"${value / 1_000_000_000:.1f} mil M"
    if value >= 1_000_000:
        return f"${value / 1_000_000:.0f} M"
    return f"${value:,.0f}"


def save_contract_value_by_department(dataframe: pd.DataFrame) -> None:
    department_summary = (
        dataframe.groupby("departamento", dropna=True)["valor_del_contrato"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    plt.figure(figsize=(12, 6))
    axis = sns.barplot(
        data=department_summary,
        x="valor_del_contrato",
        y="departamento",
        hue="departamento",
        legend=False,
    )
    plt.title("Top 10 departments by total contract value")
    plt.xlabel("Total contract value, COP")
    plt.ylabel("Department")
    axis.xaxis.set_major_formatter(mticker.FuncFormatter(format_cop_value))

    max_value = department_summary["valor_del_contrato"].max()
    axis.set_xlim(0, max_value * 1.18)

    for bar in axis.patches:
        value = bar.get_width()
        axis.text(
            value + (max_value * 0.01),
            bar.get_y() + bar.get_height() / 2,
            format_cop_value(value, 0),
            va="center",
            fontsize=8,
        )

    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "contract_value_by_department.png", dpi=160)
    plt.close()


def save_contract_value_by_modality(dataframe: pd.DataFrame) -> None:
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

    plt.figure(figsize=(14, 7))
    axis = sns.histplot(
        data=plot_dataframe,
        x="valor_del_contrato",
        hue="modalidad_de_contratacion",
        bins=35,
        element="step",
        stat="count",
        common_norm=False,
    )
    plt.xscale("log")
    plt.title("Contract value distribution by procurement modality")
    plt.xlabel("Contract value, COP, logarithmic scale")
    plt.ylabel("Contract count")
    axis.xaxis.set_major_formatter(mticker.FuncFormatter(format_cop_value))
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "contract_value_by_modality.png", dpi=160)
    plt.close()


def save_payment_progress_by_status(dataframe: pd.DataFrame) -> None:
    plot_dataframe = dataframe.dropna(
        subset=["estado_contrato", "payment_progress_ratio"]
    ).copy()
    frequent_statuses = plot_dataframe["estado_contrato"].value_counts().head(8).index
    plot_dataframe = plot_dataframe[plot_dataframe["estado_contrato"].isin(frequent_statuses)]

    plt.figure(figsize=(12, 6))
    sns.boxplot(
        data=plot_dataframe,
        x="payment_progress_ratio",
        y="estado_contrato",
        hue="estado_contrato",
        legend=False,
    )
    plt.title("Payment progress ratio by contract status")
    plt.xlabel("Payment progress ratio")
    plt.ylabel("Contract status")
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "payment_progress_by_status.png", dpi=160)
    plt.close()


def save_contract_value_by_department_and_sector(dataframe: pd.DataFrame) -> None:
    department_sector_summary = (
        dataframe.groupby(["departamento", "sector"], dropna=True)
        .agg(
            total_contract_value=("valor_del_contrato", "sum"),
            contract_count=("id_contrato", "count"),
        )
        .reset_index()
        .sort_values("total_contract_value", ascending=False)
        .head(20)
    )

    plt.figure(figsize=(16, 13))
    axis = sns.barplot(
        data=department_sector_summary,
        x="total_contract_value",
        y="departamento",
        hue="sector",
    )
    plt.title("Top departments and sectors by total contract value")
    plt.xlabel("Total contract value, COP")
    plt.ylabel("Department")
    axis.xaxis.set_major_formatter(mticker.FuncFormatter(format_cop_value))

    max_value = department_sector_summary["total_contract_value"].max()
    axis.set_xlim(0, max_value * 1.28)

    for bar in axis.patches:
        value = bar.get_width()
        if value <= 0:
            continue

        axis.text(
            value + (max_value * 0.01),
            bar.get_y() + bar.get_height() / 2,
            format_cop_value(value, 0),
            va="center",
            ha="left",
            fontsize=6,
        )

    sns.move_legend(axis, "upper left", bbox_to_anchor=(1, 1), title="sector")
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "contract_value_by_department_and_sector.png", dpi=160)
    plt.close()


def save_contract_value_fluctuation_by_modality(dataframe: pd.DataFrame) -> None:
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

    modality_year_summary = (
        plot_dataframe.groupby(
            ["contract_start_year", "modalidad_de_contratacion"], dropna=True
        )
        .agg(median_contract_value=("valor_del_contrato", "median"))
        .reset_index()
        .sort_values(["modalidad_de_contratacion", "contract_start_year"])
    )

    plt.figure(figsize=(14, 7))
    axis = sns.lineplot(
        data=modality_year_summary,
        x="contract_start_year",
        y="median_contract_value",
        hue="modalidad_de_contratacion",
        marker="o",
    )
    plt.title("Median contract value fluctuation by procurement modality")
    plt.xlabel("Contract start year")
    plt.ylabel("Median contract value")
    axis.yaxis.set_major_formatter(mticker.FuncFormatter(format_cop_value))

    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "contract_value_fluctuation_by_modality.png", dpi=160)
    plt.close()


def save_duration_payment_progress_by_status(dataframe: pd.DataFrame) -> None:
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

    plt.figure(figsize=(14, 8))
    sns.scatterplot(
        data=plot_dataframe,
        x="contract_duration_days",
        y="payment_progress_ratio",
        hue="estado_contrato",
        size="valor_del_contrato",
        sizes=(20, 300),
        alpha=0.6,
    )
    plt.title("Contract duration vs payment progress by contract status")
    plt.xlabel("Contract duration in days")
    plt.ylabel("Payment progress ratio")
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "duration_payment_progress_by_status.png", dpi=160)
    plt.close()


def save_low_vs_high_contract_value_segments(dataframe: pd.DataFrame) -> None:
    plot_dataframe = dataframe.dropna(
        subset=["valor_del_contrato", "contract_value_segment"]
    ).copy()

    segment_summary = (
        plot_dataframe.groupby("contract_value_segment", observed=True)
        .agg(
            contract_count=("id_contrato", "count"),
            total_contract_value=("valor_del_contrato", "sum"),
            median_contract_value=("valor_del_contrato", "median"),
        )
        .reset_index()
    )

    plt.figure(figsize=(10, 6))
    sns.barplot(
        data=segment_summary,
        x="contract_value_segment",
        y="contract_count",
        hue="contract_value_segment",
        legend=False,
    )
    plt.title("Contract count by value segment")
    plt.xlabel("Contract value segment")
    plt.ylabel("Contract count")
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "low_vs_high_contract_value_segments.png", dpi=160)
    plt.close()


def save_contract_value_segment_patterns(dataframe: pd.DataFrame) -> None:
    plot_dataframe = dataframe.dropna(
        subset=["valor_del_contrato", "contract_value_segment"]
    ).copy()

    segment_summary = (
        plot_dataframe.groupby("contract_value_segment", observed=True)
        .agg(
            contract_count=("id_contrato", "count"),
            total_contract_value=("valor_del_contrato", "sum"),
            median_duration_days=("contract_duration_days", "median"),
        )
        .reset_index()
    )

    figure, axes = plt.subplots(1, 3, figsize=(18, 5))

    sns.barplot(
        data=segment_summary,
        x="contract_value_segment",
        y="contract_count",
        hue="contract_value_segment",
        legend=False,
        ax=axes[0],
    )
    axes[0].set_title("Contract count")
    axes[0].set_xlabel("Value segment")
    axes[0].set_ylabel("Contracts")

    sns.barplot(
        data=segment_summary,
        x="contract_value_segment",
        y="total_contract_value",
        hue="contract_value_segment",
        legend=False,
        ax=axes[1],
    )
    axes[1].set_title("Total contract value")
    axes[1].set_xlabel("Value segment")
    axes[1].set_ylabel("Total value, COP")
    axes[1].yaxis.set_major_formatter(mticker.FuncFormatter(format_cop_value))

    sns.barplot(
        data=segment_summary,
        x="contract_value_segment",
        y="median_duration_days",
        hue="contract_value_segment",
        legend=False,
        ax=axes[2],
    )
    axes[2].set_title("Median duration")
    axes[2].set_xlabel("Value segment")
    axes[2].set_ylabel("Days")

    figure.suptitle("Low vs high contract value patterns", fontsize=15)
    figure.tight_layout()
    figure.savefig(OUTPUTS_DIR / "contract_value_segment_patterns.png", dpi=160)
    plt.close(figure)


def save_contract_value_vs_duration_by_segment(dataframe: pd.DataFrame) -> None:
    plot_dataframe = dataframe.dropna(
        subset=[
            "valor_del_contrato",
            "contract_duration_days",
            "contract_value_segment",
            "payment_progress_ratio",
        ]
    ).copy()
    plot_dataframe = plot_dataframe[
        (plot_dataframe["valor_del_contrato"] > 0)
        & (plot_dataframe["contract_duration_days"] >= 0)
    ]

    plt.figure(figsize=(14, 8))
    axis = sns.scatterplot(
        data=plot_dataframe,
        x="contract_duration_days",
        y="valor_del_contrato",
        hue="contract_value_segment",
        size="payment_progress_ratio",
        sizes=(15, 180),
        alpha=0.45,
    )
    plt.yscale("log")
    plt.title("Contract value vs duration by value segment")
    plt.xlabel("Contract duration in days")
    plt.ylabel("Contract value, COP, logarithmic scale")
    axis.yaxis.set_major_formatter(mticker.FuncFormatter(format_cop_value))
    sns.move_legend(axis, "upper left", bbox_to_anchor=(1, 1))
    plt.tight_layout()
    plt.savefig(OUTPUTS_DIR / "contract_value_vs_duration_by_segment.png", dpi=160)
    plt.close()


def create_visualizations(dataframe: pd.DataFrame) -> None:
    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
    configure_plot_style()
    save_contract_value_by_department(dataframe)
    save_contract_value_by_modality(dataframe)
    save_contract_value_by_department_and_sector(dataframe)
    save_contract_value_fluctuation_by_modality(dataframe)
    save_duration_payment_progress_by_status(dataframe)
    save_low_vs_high_contract_value_segments(dataframe)
    save_contract_value_segment_patterns(dataframe)
    save_contract_value_vs_duration_by_segment(dataframe)
