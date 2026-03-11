import pandas as pd


def _is_empty_series(series: pd.Series) -> pd.Series:
    if pd.api.types.is_string_dtype(series) or series.dtype == "object":
        return series.isna() | (series.astype(str).str.strip() == "")
    return series.isna()


def run_completeness_checks(
    df: pd.DataFrame,
    critical_columns: list[str],
    warning_columns: list[str] | None = None,
) -> pd.DataFrame:
    warning_columns = warning_columns or []
    exceptions = []

    for col in critical_columns:
        if col not in df.columns:
            continue

        failed_mask = _is_empty_series(df[col])
        failed_rows = df.loc[failed_mask]

        for _, row in failed_rows.iterrows():
            exceptions.append(
                {
                    "source_row_number": row.get("source_row_number"),
                    "transaction_id": row.get("Invoice"),
                    "check_name": "completeness_missing_critical",
                    "column_name": col,
                    "failed_value": row.get(col),
                    "issue_detail": f"Critical field '{col}' is missing or empty.",
                    "severity": "High",
                }
            )

    for col in warning_columns:
        if col not in df.columns:
            continue

        failed_mask = _is_empty_series(df[col])
        failed_rows = df.loc[failed_mask]

        for _, row in failed_rows.iterrows():
            exceptions.append(
                {
                    "source_row_number": row.get("source_row_number"),
                    "transaction_id": row.get("Invoice"),
                    "check_name": "completeness_missing_warning",
                    "column_name": col,
                    "failed_value": row.get(col),
                    "issue_detail": f"Non-critical field '{col}' is missing or empty.",
                    "severity": "Medium",
                }
            )

    return pd.DataFrame(exceptions)