import csv
from pathlib import Path

def extract_orders(file_path):
    """
    Read orders from a CSV file one record at a time.

    Args:
        file_path: Path to the source CSV file.

    Yields:
        A tuple containing:
        - source_row_number
        - order record as a dictionary
    """

    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    with file_path.open(
        mode= 'r',
        encoding= 'utf-8',
        newline= ""
    )as file :

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError(f"No columns found in the CSV file: {file_path}")

        expected_columns = {
             "order_id",
            "customer_id",
            "order_status",
            "order_purchase_timestamp",
            "order_approved_at",
            "order_delivered_carrier_date",
            "order_delivered_customer_date",
            "order_estimated_delivery_date"
        }

        actual_columns = set(reader.fieldnames)

        missing_columns = expected_columns - actual_columns

        if missing_columns :
            raise ValueError(f"Missing expected columns in the CSV file: {missing_columns}")

        for row_number , row in enumerate(reader, start=1):
            yield row_number, row