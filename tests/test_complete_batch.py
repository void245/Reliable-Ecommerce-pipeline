from src.audit import create_batch, complete_batch

batch_id = create_batch("olist_orders_dataset.csv")

complete_batch(
    batch_id = batch_id,
    status="SUCCESS",
    records_read=100,
    records_loaded=95,
    records_rejected=5,
)

