
from src.db_connection import get_connection

#==========================CREATE BATCH==========================

def create_batch(source_file):
    """
    Create a batch record in the database.
    """

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO pipeline.pipeline_audit (source_file)
            VALUES (%s)
            RETURNING batch_id;
        """

        cursor.execute(query, (source_file,))

        batch_id = cursor.fetchone()[0]

        # Permanently save the transaction
        conn.commit()

        print(f"Batch created successfully with batch_id: {batch_id}")

        return batch_id

    except Exception as e:
        conn.rollback()
        print(f"Error creating batch: {e}")
        raise

    finally:
        cursor.close()
        conn.close()

#==========================COMPLETE BATCH==========================

def complete_batch(batch_id, status, records_read, records_loaded, records_rejected, error_message=None):
    """
    Update the batch record in the database to mark it as complete.
    """

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            UPDATE pipeline.pipeline_audit
            SET
                status = %s,
                records_read = %s,
                records_loaded = %s,
                records_rejected = %s,
                ended_at = CURRENT_TIMESTAMP,
                error_message = %s
            WHERE batch_id = %s;
        """
        cursor.execute(query, (status, records_read, records_loaded, records_rejected, error_message, batch_id))

        if cursor.rowcount == 0:
            raise ValueError(f"No batch found with batch_id: {batch_id}")

        conn.commit()

        print(f"Batch {batch_id} updated successfully.")

    except Exception as e:
        conn.rollback()
        print(f"Error updating batch: {e}")
        raise

    finally:
        cursor.close()
        conn.close()

#==========================FAIL BATCH==========================

def fail_batch(batch_id, error_message):

    conn = get_connection()
    cursor = conn.cursor()

    try:
        query = """
            UPDATE pipeline.pipeline_audit
            SET
                status = 'FAILED',
                ended_at = CURRENT_TIMESTAMP,
                error_message = %s
            WHERE batch_id = %s;
        """

        cursor.execute(query, (str(error_message), batch_id))

        if cursor.rowcount == 0:
            raise ValueError(f"Batch ID {batch_id} does not exist.")

        conn.commit()

        print(f"Batch {batch_id} marked as FAILED.")

    except Exception as e:
        conn.rollback()
        print(f"Error marking batch as FAILED: {e}")
        raise

    finally:
        cursor.close()
        conn.close()

