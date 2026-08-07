# data_loader.py
import pandas as pd
import numpy as np


def load_and_clean_data(filepath):
    df = pd.read_excel(filepath, sheet_name="in")

    # Replace '*' and other placeholders with NaN
    df.replace(["*", " ", "NA", "N/A"], np.nan, inplace=True)

    # Convert numeric columns
    numeric_cols = ["CGPA", "Salary Package", "AptitudeTestScore", "AttendancePercent"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Fix corrupted CGPA (e.g., CGPA=4.49 but SGPAs are 8+)
    sgpa_cols = [c for c in df.columns if c.startswith("SGPA_Sem")]
    if sgpa_cols:
        sgpa_mean = df[sgpa_cols].mean(axis=1, skipna=True)
        mask = (df["CGPA"].isna()) | ((df["CGPA"] < 4) & (sgpa_mean >= 7))
        df.loc[mask, "CGPA"] = sgpa_mean[mask].round(2)

    # Fill missing Salary with 0
    df["Salary Package"] = df["Salary Package"].fillna(0)

    return df