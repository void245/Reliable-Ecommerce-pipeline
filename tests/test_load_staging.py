
from src.db_connection import get_connection
from src.audit import create_batch
from src.extract import extract_orders
from src.validate import validate_order
from src.load_staging import load_staging_batch


FILE_PATH = "data/olist_orders_dataset.csv"

# Create an audit record for this test run
batch_id = create_batch("staging_loader_test")

# Extract and validate the first three records
valid_records = []

for row_number, order in extract_orders(FILE_PATH):
    is_valid, reason = validate_order(order)

    if is_valid:
        valid_records.append({
            "source_row_number": row_number,
            "record": order
        })

    if len(valid_records) == 3:
        break

# Load the three records
connection = get_connection()

try:
    load_staging_batch(connection, batch_id, valid_records, commit=True)

    print("\nRetrying the same batch...")

    load_staging_batch(connection, batch_id, valid_records, commit=True)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT
            batch_id,
            source_row_number,
            order_id,
            order_status
        FROM staging.orders_ingest
        WHERE batch_id = %s
        ORDER BY source_row_number;
        """,
        (batch_id,)
    )

    rows = cursor.fetchall()

    print("\nRecords found in staging:", len(rows))

    for row in rows:
        print(row)

    cursor.close()

finally:
    connection.close()
