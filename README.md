# Hospital Appointment Booking – Missing Values Imputation

A production-oriented Python project for inspecting dirty hospital appointment data, measuring numeric spread with standard deviation, and applying forward-fill or backward-fill imputation.

## Features
- CSV input validation and clear error messages
- Missing-value profile before and after processing
- Numeric standard-deviation report (sample and population)
- Forward fill, backward fill, or both
- Optional chronological sorting and group-wise filling
- Configurable behavior in `config/settings.yaml`
- CLI entry point, unit tests, edge-case tests, and GitHub Actions CI
- Output CSV and JSON analysis report

> **Healthcare data note:** This sample contains synthetic data only. Do not use simple forward/backward filling on real clinical measurements or appointment outcomes without domain approval. Fill only fields where carrying a previous/next value is meaningful. Never fill patient identifiers, outcomes, or sensitive clinical fields blindly. In production, preserve source data, audit transformations, and review missingness patterns.

## Requirements
- Python 3.10+
- pip

## Run in one command
From the project root:

```bash
python -m pip install -e . && hospital-impute
```

This reads `data/hospital_appointments_dirty.csv` using `config/settings.yaml` and writes results to `output/`.

To run with explicit paths:

```bash
hospital-impute --input data/hospital_appointments_dirty.csv --config config/settings.yaml
```

Alternative without installing the package:

```bash
PYTHONPATH=src python -m hospital_imputer.main --input data/hospital_appointments_dirty.csv --config config/settings.yaml
```

## Configuration
Edit `config/settings.yaml` rather than changing source code. Key settings:
- `strategy`: `ffill`, `bfill`, or `ffill_bfill`
- `sort_by`: optional chronological column
- `group_by`: optional grouping columns (e.g. `doctor_id`)
- `columns`: columns allowed to be imputed; an empty list means all columns except excluded columns
- `exclude_columns`: columns that must never be imputed
- `limit`: maximum consecutive missing values to fill; `null` means unlimited

## Outputs
- `output/hospital_appointments_imputed.csv`
- `output/analysis_report.json`

The report includes row/column counts, missing-value counts, missing percentages, and numeric standard deviations. Standard deviation is calculated on available numeric observations; it is not itself an imputation method.

## Tests

```bash
python -m pip install -e ".[dev]"
pytest -q
```

## Data assumptions and safeguards
- Input must be a readable CSV with a header and at least one data row.
- Empty strings are treated as missing by pandas.
- Sorting is optional. If enabled, the sort column must exist.
- Group-wise filling prevents values from one doctor/department being carried into another.
- Forward/backward fill follows row order. Use a trustworthy time sort before filling time-dependent records.
- Leading gaps remain after forward fill; trailing gaps remain after backward fill.
- A two-direction strategy applies forward fill first, then backward fill.
- Non-numeric columns are included in the missingness profile; standard deviation is reported only for numeric columns.
- No source file is overwritten.

## GitHub setup
1. Create an empty repository on GitHub.
2. In VS Code, open this project folder and open **Terminal → New Terminal**.
3. Run the commands in `docs/GITHUB_VSCODE.md`.
4. Push to GitHub. The included workflow runs tests on pushes and pull requests.

## License
MIT (add a `LICENSE` file if you intend to distribute this project publicly).
