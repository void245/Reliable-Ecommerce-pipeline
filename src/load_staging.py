
def load_staging_batch(connection, batch_id, records, commit=True):
    """
    Load one batch of validated records into PostgreSQL staging.
    """

    query = """
        INSERT INTO staging.orders_ingest (
            batch_id,
            source_row_number,
            order_id,
            customer_id,
            order_status,
            order_purchase_timestamp,
            order_approved_at,
            order_delivered_carrier_date,
            order_delivered_customer_date,
            order_estimated_delivery_date
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (batch_id, source_row_number)
        DO NOTHING;
    """

    values = []

    # Step 1: Prepare all records
    for item in records:
        order = item["record"]

        values.append((
            batch_id,
            item["source_row_number"],
            order["order_id"],
            order["customer_id"],
            order["order_status"],
            order["order_purchase_timestamp"],
            order["order_approved_at"],
            order["order_delivered_carrier_date"],
            order["order_delivered_customer_date"],
            order["order_estimated_delivery_date"]
        ))

    # Step 2: Execute database insertion once per batch
    if not values:
        return

    cursor = connection.cursor()

    try:
        cursor.executemany(query, values)

        if commit:
            connection.commit()

        print(f"Batch loaded successfully: {len(values)} records attempted.")

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
