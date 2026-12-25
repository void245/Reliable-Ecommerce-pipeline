from src.audit import create_batch

batch_id = create_batch("olist_orders_dataset.csv")

print(f"Batch ID returned: {batch_id}")