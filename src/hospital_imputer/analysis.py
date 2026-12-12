import math
import pandas as pd

def missing_profile(df: pd.DataFrame) -> dict:
    counts = df.isna().sum()
    total = len(df)
    return {
        col: {
            "missing_count": int(counts[col]),
            "missing_percent": round(float(counts[col]) / total * 100, 2) if total else 0.0,
        }
        for col in df.columns
    }

def standard_deviation_report(df: pd.DataFrame) -> dict:
    report = {}
    numeric = df.select_dtypes(include="number")
    for col in numeric.columns:
        values = numeric[col].dropna()
        report[col] = {
            "count": int(values.count()),
            "mean": None if values.empty else float(values.mean()),
            "sample_std": None if values.count() < 2 else float(values.std(ddof=1)),
            "population_std": None if values.empty else float(values.std(ddof=0)),
        }
    return report

def build_report(before: pd.DataFrame, after: pd.DataFrame) -> dict:
    return {
        "rows": int(len(before)),
        "columns": int(len(before.columns)),
        "missing_before": missing_profile(before),
        "missing_after": missing_profile(after),
        "standard_deviation_before": standard_deviation_report(before),
        "standard_deviation_after": standard_deviation_report(after),
    }
