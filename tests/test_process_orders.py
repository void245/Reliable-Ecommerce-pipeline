
from src.process_orders import process_orders

FILE_PATH = "data/olist_orders_dataset.csv"

result = process_orders(FILE_PATH, batch_size=1000)

print("Records read:", result["records_read"])
print("Valid records:", result["records_valid"])
print("Rejected records:", result["records_rejected"])

total_batches = 0
first_batch_size = 0
last_batch_size = 0

for batch_number, batch in enumerate(result["batches"], start=1):

    if batch_number == 1:
        first_batch_size = len(batch)
        print("\nFirst record in first batch:")
        print(batch[0])

    total_batches = batch_number
    last_batch_size = len(batch)

print("\nTotal batches:", total_batches)
print("First batch size:", first_batch_size)
print("Last batch size:", last_batch_size)
