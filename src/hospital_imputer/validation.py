from pathlib import Path
import pandas as pd

class InputValidationError(ValueError):
    """Raised when an input dataset or configuration is invalid."""

def load_csv(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise InputValidationError(f"Input file does not exist: {path}")
    if not path.is_file():
        raise InputValidationError(f"Input path is not a file: {path}")
    try:
        df = pd.read_csv(path)
    except pd.errors.EmptyDataError as exc:
        raise InputValidationError("Input CSV is empty or has no header.") from exc
    except (OSError, UnicodeError, pd.errors.ParserError) as exc:
        raise InputValidationError(f"Could not read CSV: {exc}") from exc
    if df.empty:
        raise InputValidationError("Input CSV contains no data rows.")
    if len(df.columns) == 0:
        raise InputValidationError("Input CSV has no columns.")
    if df.columns.duplicated().any():
        raise InputValidationError("Input CSV contains duplicate column names.")
    return df

def validate_columns(df: pd.DataFrame, columns: list[str], setting_name: str) -> None:
    missing = [c for c in columns if c not in df.columns]
    if missing:
        raise InputValidationError(
            f"Unknown column(s) in {setting_name}: {', '.join(missing)}"
        )
