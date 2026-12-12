import pandas as pd
import pytest
from hospital_imputer.validation import InputValidationError, load_csv, validate_columns

def test_missing_file_fails(tmp_path):
    with pytest.raises(InputValidationError, match="does not exist"):
        load_csv(tmp_path / "missing.csv")

def test_empty_csv_fails(tmp_path):
    path = tmp_path / "empty.csv"
    path.write_text("", encoding="utf-8")
    with pytest.raises(InputValidationError):
        load_csv(path)

def test_header_only_csv_fails(tmp_path):
    path = tmp_path / "header.csv"
    path.write_text("a,b\n", encoding="utf-8")
    with pytest.raises(InputValidationError, match="no data rows"):
        load_csv(path)

def test_unknown_column_fails():
    with pytest.raises(InputValidationError, match="Unknown column"):
        validate_columns(pd.DataFrame({"a": [1]}), ["z"], "test")
