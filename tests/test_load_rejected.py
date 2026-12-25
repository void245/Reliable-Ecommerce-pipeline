from src.db_connection import get_connection
from src.audit import create_batch
from src.load_rejected import load_rejected_records

batch_id = create_batch("rejected_loader_test")

rejected_records = [
    {
        "source_row_number": 10,
        "record": {
            "order_id": "",
            "customer_id": "cust123",
            "order_status": "delivered"
        },
        "reason": "Missing required field: order_id"
    },
    {
        "source_row_number": 20,
        "record": {
            "order_id": "abc123",
            "customer_id": "",
            "order_status": "delivered"
        },
        "reason": "Missing required field: customer_id"
    }
]

connection = get_connection()

try:
    load_rejected_records(connection, batch_id, rejected_records, commit=True)

    print("\nRetrying rejected records...")
    

    load_rejected_records(connection,batch_id,rejected_records, commit=True)
    cursor = connection.cursor()
    
    cursor.execute(
        """
        SELECT
            batch_id,
            source_row_number,
            record_data,
            rejection_reason
        FROM pipeline.rejected_records
        WHERE batch_id = %s
        ORDER BY source_row_number;
        """,
        (batch_id,)
    )

    
    for row in cursor.fetchall():
        print(row)

    cursor.close()
finally:
    connection.close()