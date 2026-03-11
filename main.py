print("main.py started")

from src.config import (
    RAW_FILE,
    DATE_COLUMNS,
    REQUIRED_COLUMNS,
    COMPLETENESS_CRITICAL_COLUMNS,
    COMPLETENESS_WARNING_COLUMNS,
    OUTPUT_DIR,
)
from src.ingestion import load_transactions, validate_expected_columns
from src.checks.completeness import run_completeness_checks


def main():
    print("inside main()")
    print("RAW_FILE path:", RAW_FILE)

    df = load_transactions(RAW_FILE, date_columns=DATE_COLUMNS)
    print("file loaded")

    validate_expected_columns(df, REQUIRED_COLUMNS)
    print("columns validated")

    completeness_exceptions = run_completeness_checks(
        df=df,
        critical_columns=COMPLETENESS_CRITICAL_COLUMNS,
        warning_columns=COMPLETENESS_WARNING_COLUMNS,
    )
    print("checks finished")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIR / "completeness_exceptions.csv"
    completeness_exceptions.to_csv(output_file, index=False)

    print(f"Loaded {len(df)} rows")
    print(f"Completeness exceptions found: {len(completeness_exceptions)}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()