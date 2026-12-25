import csv

file_path = "data/olist_orders_dataset.csv"

with open(file_path, mode='r', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    print(f"Column names: {reader.fieldnames}")

    print("\nFirst 5 rows:")

    for i , row in enumerate(reader):
        if i>= 5:
            break
        print(row)