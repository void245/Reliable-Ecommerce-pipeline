
def create_batches(records, batch_size=1000):
    """
    Split an iterable into batches.

    Each yielded batch contains at most batch_size records.
    """

    batch = []

    for record in records:
        batch.append(record)

        if len(batch) == batch_size:
            yield batch
            batch = []

    # Return remaining records
    if batch:
        yield batch
