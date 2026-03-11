import pandas as pd


COLUMN_RENAME_MAP = {
    "InvoiceNo": "Invoice",
    "UnitPrice": "Price",
    "CustomerID": "Customer ID",
}


def standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize known column name variations so checks can work consistently
    across similar retail transaction datasets.
    """
    df = df.rename(columns=COLUMN_RENAME_MAP)
    df.columns = [col.strip() for col in df.columns]
    return df


def load_transactions(file_path: str, date_columns: list[str] | None = None) -> pd.DataFrame:
    """
    Load raw transactional CSV data and perform lightweight standardization.
    """
    df = pd.read_csv(file_path)

    df = standardize_columns(df)

    if date_columns:
        for col in date_columns:
            if col in df.columns:
                df[col] = pd.to_datetime(df[col], errors="coerce")

    # Preserve original row traceability for exception reporting
    df = df.reset_index(drop=True)
    df.insert(0, "source_row_number", df.index + 2)  
    # +2 because CSV row 1 is usually header and data starts on line 2

    return df


def validate_expected_columns(df: pd.DataFrame, required_columns: list[str]) -> None:
    """
    Raise an error if expected columns are missing.
    """
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing expected columns: {missing}")