# Design Notes

## Architecture
- `validation.py`: CSV loading and schema/configuration checks.
- `analysis.py`: missingness and standard-deviation summaries.
- `imputation.py`: pure transformation function; does not write files.
- `main.py`: CLI orchestration, configuration loading, logging, and output.

## Decisions
1. Keep input data immutable; write a separate output file.
2. Keep operational settings in YAML, not hard-coded in transformation logic.
3. Make imputation strategy explicit and reject unsupported values.
4. Allow grouping to prevent values crossing doctor/department boundaries.
5. Keep IDs excluded by default in the sample configuration.
6. Report both sample (`ddof=1`) and population (`ddof=0`) standard deviation.
7. Use exit code 2 for expected input/configuration/runtime errors.

## Production considerations
- Add structured logs and monitoring in the deployment environment.
- Store input/output artifacts in access-controlled storage.
- Add a data dictionary and approved per-column imputation policy.
- Consider validation rules for date ranges, categorical vocabularies, and duplicate appointment IDs.
- For clinical use, require clinical governance and an auditable approval process.
