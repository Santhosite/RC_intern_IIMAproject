# Income and Consumption: IIM Ahmedabad Research Assistant Selection Task (2025)

**Type:** Data task for the research-assistant internship selection at IIM Ahmedabad
**Author:** Santhosh
**Language:** Python (Jupyter notebook)

## Overview

This project analyses a cross-section of households to study the relationship between **income and consumption**. It has five parts:

1. **Income distribution:** summary statistics and a histogram with the mean, median and mode marked.
2. **Distribution fitting:** lognormal and gamma distributions fitted to income by maximum likelihood (Nelder–Mead) and compared by AIC/BIC. **The lognormal fits better** (AIC 24,805 vs 24,869).
3. **Consumption function:** OLS regression of consumption on income and a head-of-household dummy. The **marginal propensity to consume is 0.58** (p < 0.001). The head-of-household dummy is not significant (p = 0.60).
4. The same regression run **separately** for households with `Head of HH` = 1 and = 0.
5. **Average propensity to consume** (consumption ÷ income) regressed on income. The slope is negative, so the APC falls as income rises.

The submitted report is in `04_output/RC_Intern_Kumar_M_2025.pdf`.

## Data

| File | Description | Rows |
|---|---|---|
| `01_data_raw/iima_consumption_data.csv` | Data provided with the selection task | 961 |
| `02_data_clean/iima_consumption_data_cleaned.csv` | After dropping households with zero consumption | 939 |

Neither file has a header row. Columns, in order:

| Column | Name used in code | Meaning |
|---|---|---|
| 1 | `Income` | Household income |
| 2 | `Consumption` | Household consumption expenditure |
| 3 | `Head of HH` | Head-of-household dummy (1/0), as defined in the task |

## Requirements

- Python 3.11 or later (originally run in Google Colab, Python 3.13)
- Packages in `requirements.txt`:
  ```bash
  pip install -r requirements.txt
  ```
- Runtime: a few seconds

## Folder structure

```
.
├── requirements.txt
├── 01_data_raw/iima_consumption_data.csv
├── 02_data_clean/iima_consumption_data_cleaned.csv
├── 03_scripts/
│   ├── 01_clean_data.py          # raw -> cleaned data (drops zero-consumption rows)
│   └── 02_analysis.ipynb         # all analysis, figures and regression tables
└── 04_output/
    ├── figures/                  # 5 figures saved by the notebook
    └── RC_Intern_Kumar_M_2025.pdf  # submitted report
```

## How to reproduce

From the project root:

```bash
pip install -r requirements.txt
python 03_scripts/01_clean_data.py                 # optional: recreates the cleaned CSV
jupyter nbconvert --to notebook --execute --inplace 03_scripts/02_analysis.ipynb
```

You can also open `03_scripts/02_analysis.ipynb` in Jupyter or VS Code and run all cells.

## Changes made for reproducibility

- The notebook no longer uses `google.colab.files.upload()`. It reads the cleaned CSV from the repository with a relative path, so it runs outside Colab.
- The single long code cell has been split into five sections with explanations, and the outputs are saved in the notebook.
- Figures are saved to `04_output/figures/`.
- `01_clean_data.py` documents the cleaning rule. It recreates the cleaned file exactly: same values, with one cosmetic difference in number formatting (`112501` is written as `112501.0`).
- Folders and files were renamed so that no names contain spaces (`03_script` → `03_scripts`, `02_data_cleaned` → `02_data_clean`).
