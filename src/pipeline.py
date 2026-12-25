from pathlib import Path

from src.audit import create_batch, complete_batch, fail_batch
from src.db_connection import get_connection
from src.prepare_batches import prepare_batches
from src.load_staging import load_staging_batch
from src.load_rejected import load_rejected_records

def run_pipeline(file_path, batch_size=1000):
    """
    Run the entire pipeline: extract, validate, and load records in batches.
    """
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    batch_id = create_batch(file_path.name)

    connection = None

    records_read = 0
    records_loaded = 0
    records_rejected = 0

    try:
        connection = get_connection()

        print(f"\nStarting pipeline. Batch ID: {batch_id}")

        for batch_number, (valid_records, rejected_records, _ )in enumerate(prepare_batches(file_path, batch_size),start=1):
            current_batch_size = len(valid_records)+ len(rejected_records)

            print(f"\nProcessing batch {batch_number}: {current_batch_size} records")

            # load valid records without committing yet

            load_staging_batch(connection,batch_id,valid_records,commit=False)

            # load rejected records without committing yet

            load_rejected_records(connection,batch_id,rejected_records,commit=False)

            # both operations succeed together
            connection.commit()

            records_read += current_batch_size
            records_loaded += len(valid_records)
            records_rejected += len(rejected_records)

            print(f"Batch {batch_number} committed successfully")

            # mark entire pipeline execution successful

        complete_batch(
            batch_id=batch_id,
            status="SUCCESS",
            records_read=records_read,
            records_loaded=records_loaded,
            records_rejected=records_rejected
        )
        
        print("\n========== PIPELINE SUMMARY ==========")
        print("Batch ID:", batch_id)
        print("Records read:", records_read)
        print("Records loaded:", records_loaded)
        print("Records rejected:", records_rejected)
        print("Status: SUCCESS")

        return batch_id

    except Exception as e:

        if connection is not None:
            connection.rollback()

        fail_batch(batch_id, str(e))

        print("\nPipeline failed.")
        print("Error:", e)

        raise

    finally:
        if connection is not None:
            connection.close()
