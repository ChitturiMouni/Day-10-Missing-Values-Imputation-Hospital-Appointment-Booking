import pandas as pd
from .validation import validate_columns, InputValidationError

VALID_STRATEGIES = {"ffill", "bfill", "ffill_bfill"}

def impute_missing_values(
    df: pd.DataFrame,
    strategy: str,
    columns: list[str] | None = None,
    exclude_columns: list[str] | None = None,
    group_by: list[str] | None = None,
    sort_by: str | None = None,
    limit: int | None = None,
) -> pd.DataFrame:
    if strategy not in VALID_STRATEGIES:
        raise InputValidationError(
            f"Invalid strategy '{strategy}'. Choose one of: {', '.join(sorted(VALID_STRATEGIES))}."
        )
    if limit is not None and (not isinstance(limit, int) or limit < 1):
        raise InputValidationError("limit must be a positive integer or null.")
    group_by = group_by or []
    exclude_columns = exclude_columns or []
    validate_columns(df, group_by, "group_by")
    validate_columns(df, exclude_columns, "exclude_columns")
    if sort_by:
        validate_columns(df, [sort_by], "sort_by")

    result = df.copy()
    original_index = result.index
    if sort_by:
        result = result.sort_values(sort_by, kind="stable")

    candidates = columns if columns else list(result.columns)
    validate_columns(result, candidates, "columns")
    candidates = [c for c in candidates if c not in exclude_columns]
    if not candidates:
        return result.sort_index() if sort_by else result

    def fill(frame: pd.DataFrame) -> pd.DataFrame:
        if strategy == "ffill":
            frame[candidates] = frame[candidates].ffill(limit=limit)
        elif strategy == "bfill":
            frame[candidates] = frame[candidates].bfill(limit=limit)
        else:
            frame[candidates] = frame[candidates].ffill(limit=limit).bfill(limit=limit)
        return frame

    if group_by:
        result[candidates] = (
            result.groupby(group_by, dropna=False, sort=False)[candidates]
            .transform(lambda group: group.ffill(limit=limit) if strategy == "ffill"
                       else group.bfill(limit=limit) if strategy == "bfill"
                       else group.ffill(limit=limit).bfill(limit=limit))
        )
    else:
        result = fill(result)

    # Keep sorted row order when sort_by is configured; otherwise preserve input order.
    if not sort_by:
        result = result.loc[original_index]
    return result
