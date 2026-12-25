
from src.extract import extract_orders
from src.validate import validate_order
from src.batch import create_batches


def process_orders(file_path, batch_size=1000):
    valid_records = []
    rejected_records = []

    for row_number, order in extract_orders(file_path):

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

    batches = create_batches(valid_records, batch_size)

    return {
        "records_read": len(valid_records) + len(rejected_records),
        "records_valid": len(valid_records),
        "records_rejected": len(rejected_records),
        "rejected_records": rejected_records,
        "batches": batches
    }
