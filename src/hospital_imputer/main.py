import argparse
import json
import logging
from pathlib import Path
import sys
import yaml

from .analysis import build_report
from .imputation import impute_missing_values
from .validation import InputValidationError, load_csv

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
logger = logging.getLogger("hospital-imputer")

def read_settings(path: str) -> dict:
    config_path = Path(path)
    if not config_path.exists():
        raise InputValidationError(f"Configuration file not found: {config_path}")
    try:
        with config_path.open("r", encoding="utf-8") as stream:
            settings = yaml.safe_load(stream) or {}
    except (OSError, yaml.YAMLError) as exc:
        raise InputValidationError(f"Could not read configuration: {exc}") from exc
    if not isinstance(settings, dict):
        raise InputValidationError("Configuration must contain a YAML mapping.")
    return settings

def run(input_path: str, config_path: str) -> tuple[Path, Path]:
    settings = read_settings(config_path)
    df = load_csv(input_path or settings.get("input_path", ""))
    out_dir = Path(settings.get("output_dir", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    imputed = impute_missing_values(
        df,
        strategy=settings.get("strategy", "ffill"),
        columns=settings.get("columns") or None,
        exclude_columns=settings.get("exclude_columns") or [],
        group_by=settings.get("group_by") or [],
        sort_by=settings.get("sort_by") or None,
        limit=settings.get("limit"),
    )
    report = build_report(df, imputed)
    csv_path = out_dir / "hospital_appointments_imputed.csv"
    report_path = out_dir / "analysis_report.json"
    imputed.to_csv(csv_path, index=False)
    report_path.write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf-8")
    logger.info("Processed %s rows. Remaining missing cells: %s",
                len(imputed), int(imputed.isna().sum().sum()))
    logger.info("CSV output: %s", csv_path)
    logger.info("Analysis report: %s", report_path)
    return csv_path, report_path

def main() -> int:
    parser = argparse.ArgumentParser(description="Hospital appointment missing-value imputation")
    parser.add_argument("--input", default=None, help="Input CSV path (overrides config)")
    parser.add_argument("--config", default="config/settings.yaml", help="YAML settings path")
    args = parser.parse_args()
    try:
        run(args.input, args.config)
    except (InputValidationError, OSError, ValueError, TypeError) as exc:
        logger.error("%s", exc)
        return 2
    return 0

if __name__ == "__main__":
    sys.exit(main())
