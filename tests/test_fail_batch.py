from src.audit import create_batch, fail_batch

batch_id = create_batch("orders.csv")

fail_batch(
    batch_id=batch_id,
    error_message="Test failure message"
)
