
from src.extract import extract_orders
from src.validate import validate_order


def prepare_batches(file_path, batch_size=1000):
    """
    Extract and validate source records in batches.

    Yields:
        valid_records, rejected_records, records_read
    """

    valid_records = []
    rejected_records = []
    records_read = 0

    for row_number, order in extract_orders(file_path):

        records_read += 1

        is_valid, reason = validate_order(order)

        if is_valid:
            valid_records.append({
                "source_row_number": row_number,
                "record": order
            })
        else:
            rejected_records.append({
                "source_row_number": row_number,
                "record": order,
                "reason": reason
            })

        if records_read % batch_size == 0:
            yield valid_records, rejected_records, records_read

            valid_records = []
            rejected_records = []

    # Handle the remaining records
    if valid_records or rejected_records:
        yield valid_records, rejected_records, records_read
