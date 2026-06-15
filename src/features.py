import numpy as np
import pandas as pd


def add_contract_duration_days(dataframe: pd.DataFrame) -> pd.DataFrame:
    enriched_dataframe = dataframe.copy()

    if {"fecha_de_inicio_del_contrato", "fecha_de_fin_del_contrato"}.issubset(
        enriched_dataframe.columns
    ):
        enriched_dataframe["contract_duration_days"] = (
            enriched_dataframe["fecha_de_fin_del_contrato"]
            - enriched_dataframe["fecha_de_inicio_del_contrato"]
        ).dt.days
        enriched_dataframe.loc[
            enriched_dataframe["contract_duration_days"] < 0, "contract_duration_days"
        ] = np.nan

    return enriched_dataframe


def add_contract_start_year(dataframe: pd.DataFrame) -> pd.DataFrame:
    enriched_dataframe = dataframe.copy()

    if "fecha_de_inicio_del_contrato" in enriched_dataframe.columns:
        enriched_dataframe["contract_start_year"] = enriched_dataframe[
            "fecha_de_inicio_del_contrato"
        ].dt.year

    return enriched_dataframe


def add_payment_progress_ratio(dataframe: pd.DataFrame) -> pd.DataFrame:
    enriched_dataframe = dataframe.copy()

    if {"valor_pagado", "valor_del_contrato"}.issubset(enriched_dataframe.columns):
        enriched_dataframe["payment_progress_ratio"] = np.where(
            enriched_dataframe["valor_del_contrato"] > 0,
            enriched_dataframe["valor_pagado"] / enriched_dataframe["valor_del_contrato"],
            np.nan,
        )
        enriched_dataframe["payment_progress_ratio"] = enriched_dataframe[
            "payment_progress_ratio"
        ].clip(lower=0, upper=1)

    return enriched_dataframe


def add_contract_value_segment(dataframe: pd.DataFrame) -> pd.DataFrame:
    enriched_dataframe = dataframe.copy()

    if "valor_del_contrato" in enriched_dataframe.columns:
        value_bins = [-np.inf, 10_000_000, 100_000_000, 1_000_000_000, np.inf]
        value_labels = ["low", "medium", "high", "very_high"]
        enriched_dataframe["contract_value_segment"] = pd.cut(
            enriched_dataframe["valor_del_contrato"],
            bins=value_bins,
            labels=value_labels,
        )

    return enriched_dataframe


def add_derived_columns(dataframe: pd.DataFrame) -> pd.DataFrame:
    enriched_dataframe = add_contract_duration_days(dataframe)
    enriched_dataframe = add_contract_start_year(enriched_dataframe)
    enriched_dataframe = add_payment_progress_ratio(enriched_dataframe)
    enriched_dataframe = add_contract_value_segment(enriched_dataframe)
    return enriched_dataframe
