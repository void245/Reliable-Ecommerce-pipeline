
from src.prepare_batches import prepare_batches

FILE_PATH = "data/olist_orders_dataset.csv"

total_read = 0
total_valid = 0
total_rejected = 0
total_batches = 0

for valid, rejected, records_read in prepare_batches(
    FILE_PATH,
    batch_size=1000
):
    total_batches += 1
    total_read += len(valid) + len(rejected)
    total_valid += len(valid)
    total_rejected += len(rejected)

    print(
        f"Batch {total_batches}: "
        f"Valid={len(valid)}, "
        f"Rejected={len(rejected)}, "
        f"Total={len(valid) + len(rejected)}"
    )

print("\n========== FINAL SUMMARY ==========")
print("Total batches:", total_batches)
print("Records read:", total_read)
print("Valid records:", total_valid)
print("Rejected records:", total_rejected)
