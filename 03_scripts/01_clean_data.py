"""
01_clean_data.py

Purpose : Clean the raw IIMA household data.
Input   : 01_data_raw/iima_consumption_data.csv
          (no header; columns = income, consumption, head-of-household dummy)
Output  : 02_data_clean/iima_consumption_data_cleaned.csv

Cleaning rule: drop households that report zero consumption (22 of 961 rows).
Running this script reproduces the cleaned file in the repository exactly.

Usage (from the project root):  python 03_scripts/01_clean_data.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]          # project root
RAW = ROOT / "01_data_raw" / "iima_consumption_data.csv"
CLEAN = ROOT / "02_data_clean" / "iima_consumption_data_cleaned.csv"

df = pd.read_csv(RAW, header=None)
print(f"Raw data: {len(df)} households")

df = df.dropna()            # no missing values in the current file, kept as a safeguard
df = df[df[1] != 0]         # column 1 = consumption; drop zero-consumption households

df.to_csv(CLEAN, header=False, index=False)
print(f"Cleaned data: {len(df)} households -> {CLEAN.relative_to(ROOT)}")
