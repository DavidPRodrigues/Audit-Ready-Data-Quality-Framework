from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DIR = DATA_DIR / "raw"
OUTPUT_DIR = DATA_DIR / "outputs"

RAW_FILE = RAW_DIR / "online_retail_II.csv"

DATE_COLUMNS = ["InvoiceDate"]

REQUIRED_COLUMNS = [
    "Invoice",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "Price",
    "Customer ID",
    "Country",
]

COMPLETENESS_CRITICAL_COLUMNS = [
    "Invoice",
    "StockCode",
    "Quantity",
    "InvoiceDate",
    "Price",
]

COMPLETENESS_WARNING_COLUMNS = [
    "Description",
    "Customer ID",
    "Country",
]