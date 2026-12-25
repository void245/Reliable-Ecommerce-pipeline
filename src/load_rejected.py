import json
from psycopg2.extras import Json

def load_rejected_records(connection, batch_id, rejected_records, commit=True):
    """
    Store invalid records in pipeline.rejected_records.
    """

    if not rejected_records:
        print("No rejected records to load.")
        return

    query =  """
        INSERT INTO pipeline.rejected_records (
            batch_id,
            source_row_number,
            record_data,
            rejection_reason
        )
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (batch_id, source_row_number)
        DO NOTHING;
    """

    values = []

    for item in rejected_records:
        values.append((
            batch_id,
            item["source_row_number"],
            Json(item["record"]),
            item["reason"]
        ))

    cursor = connection.cursor()

    try:
        cursor.executemany(query, values)
        if commit:
            connection.commit()

        print(
            f"Rejected records stored: {len(values)}"
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
