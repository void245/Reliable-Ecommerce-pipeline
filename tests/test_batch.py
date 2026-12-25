from src.batch import create_batches

records = list(range(1,11))

batches = create_batches(records, batch_size=3)

for batch_number, batch in enumerate(batches, start=1):
    print(f"Batch {batch_number}: {batch}")
    