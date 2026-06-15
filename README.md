# SECOP II Public Contracts Analysis

Final programming project for an exploratory data analysis workflow in Python.

## Dataset

This project uses the official Colombian open dataset **SECOP II - Contratos Electronicos** from Datos Abiertos Colombia.

- Source: https://www.datos.gov.co/Estad-sticas-Nacionales/SECOP-II-Contratos-Electr-nicos/jbjy-vk9h
- Socrata dataset id: `jbjy-vk9h`
- Provider: Agencia Nacional de Contratacion Publica - Colombia Compra Eficiente
- Minimum requirements: the portal reports more than 5 million records and 84 columns, so the dataset exceeds the requested 8,000 records and 15 variables.

The project downloads a manageable analytical sample from the public API instead of storing the full dataset in the repository. The executed sample contains 50,000 records and 43 variables.

## Analytical Questions

1. Which departments and sectors concentrate the highest contract values?
2. How do contract values differ by procurement modality and contract type?
3. What is the relationship between contract duration, payment progress, and contract status?
4. Are there supplier or regional groups with unusual payment or execution patterns?

## Project Structure

```text
.
|-- main.py
|-- requirements.txt
|-- data/
|   |-- README.md
|-- docs/
|   |-- ai_usage.md
|-- outputs/
|   |-- README.md
|-- report/
|   |-- final_report.md
|-- src/
|   |-- __init__.py
|   |-- analysis.py
|   |-- cleaning.py
|   |-- config.py
|   |-- data_loading.py
|   |-- features.py
|   |-- visualization.py
|-- tests/
|   |-- test_features.py
```

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run

Download the dataset sample:

```bash
python main.py download
```

Run the complete analysis:

```bash
python main.py analyze
```

Run tests:

```bash
pytest
```

## Expected Outputs

The analysis creates:

- `data/secop_contracts_sample.csv`
- `outputs/structure_summary.csv`
- `outputs/missing_values.csv`
- `outputs/descriptive_summary.csv`
- `outputs/group_analysis.csv`
- `outputs/data_quality_actions.csv`
- `outputs/contract_value_by_department.png`
- `outputs/contract_value_by_modality.png`
- `outputs/payment_progress_by_status.png`

## How to Review the Results

The main written deliverable is `report/final_report.md`. The supporting evidence is in `outputs/`:

- `data_quality_actions.csv`: identified quality issues and treatments.
- `structure_summary.csv`: columns, data types, null counts, and unique values.
- `missing_values.csv`: missing data percentages after cleaning and enrichment.
- `group_analysis.csv`: comparative analysis by department and sector.
- `*.png`: interpreted visualizations used in the report.

## Notes

The source code is written in English using `snake_case`. The written report is in Spanish because it is intended for class submission.
