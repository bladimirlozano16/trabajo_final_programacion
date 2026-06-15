import pandas as pd

from src.features import add_derived_columns


def test_add_derived_columns_creates_expected_fields():
    dataframe = pd.DataFrame(
        {
            "fecha_de_firma": pd.to_datetime(["2025-01-15"]),
            "fecha_de_inicio_del_contrato": pd.to_datetime(["2025-01-20"]),
            "fecha_de_fin_del_contrato": pd.to_datetime(["2025-02-19"]),
            "valor_del_contrato": [1000000],
            "valor_pagado": [500000],
        }
    )

    result = add_derived_columns(dataframe)

    assert result.loc[0, "contract_duration_days"] == 30
    assert result.loc[0, "contract_start_year"] == 2025
    assert result.loc[0, "payment_progress_ratio"] == 0.5
    assert result.loc[0, "contract_value_segment"] == "low"
