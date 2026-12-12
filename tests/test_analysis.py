import pandas as pd
from hospital_imputer.analysis import missing_profile, standard_deviation_report, build_report

def test_missing_profile_percent():
    df = pd.DataFrame({"a": [1, None], "b": ["x", "y"]})
    assert missing_profile(df)["a"]["missing_count"] == 1
    assert missing_profile(df)["a"]["missing_percent"] == 50.0

def test_standard_deviation_sample_and_population():
    df = pd.DataFrame({"wait": [10, 20, 30]})
    report = standard_deviation_report(df)["wait"]
    assert report["sample_std"] > report["population_std"]
    assert report["count"] == 3

def test_single_value_sample_std_is_null():
    report = standard_deviation_report(pd.DataFrame({"x": [5]}))["x"]
    assert report["sample_std"] is None
