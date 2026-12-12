import pandas as pd
import pytest
from hospital_imputer.imputation import impute_missing_values
from hospital_imputer.validation import InputValidationError

def test_forward_fill():
    df = pd.DataFrame({"x": [1, None, 3]})
    out = impute_missing_values(df, "ffill")
    assert out["x"].tolist() == [1.0, 1.0, 3.0]

def test_backward_fill_leading_gap():
    df = pd.DataFrame({"x": [None, 2, 3]})
    out = impute_missing_values(df, "bfill")
    assert out["x"].tolist() == [2.0, 2.0, 3.0]

def test_two_direction_fill():
    df = pd.DataFrame({"x": [None, 2, None]})
    out = impute_missing_values(df, "ffill_bfill")
    assert out["x"].tolist() == [2.0, 2.0, 2.0]

def test_all_missing_stays_missing():
    df = pd.DataFrame({"x": [None, None]})
    out = impute_missing_values(df, "ffill_bfill")
    assert out["x"].isna().all()

def test_limit_leaves_long_gap():
    df = pd.DataFrame({"x": [1, None, None, 4]})
    out = impute_missing_values(df, "ffill", limit=1)
    assert out["x"].isna().sum() == 1

def test_group_fill_does_not_cross_groups():
    df = pd.DataFrame({"doctor": ["A", "B", "A"], "x": [10, None, None]})
    out = impute_missing_values(df, "ffill", columns=["x"], group_by=["doctor"])
    assert pd.isna(out.loc[1, "x"])
    assert out.loc[2, "x"] == 10

def test_excluded_identifier_is_not_filled():
    df = pd.DataFrame({"patient_id": ["P1", None], "x": [1, None]})
    out = impute_missing_values(df, "ffill", exclude_columns=["patient_id"])
    assert pd.isna(out.loc[1, "patient_id"])
    assert out.loc[1, "x"] == 1

def test_invalid_strategy():
    with pytest.raises(InputValidationError):
        impute_missing_values(pd.DataFrame({"x": [1]}), "mean")
