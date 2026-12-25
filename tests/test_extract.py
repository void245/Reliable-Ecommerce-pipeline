from src.extract import extract_orders

FILE_PATH = "data/olist_orders_dataset.csv"

count = 0

for row_number, order in extract_orders(FILE_PATH):
    if count < 5:
        print("Source row:", row_number)
        print("Order ID:", order["order_id"])
        print("Status:", order["order_status"])
        print("-" * 40)

    count += 1

print("Total records extracted:", count)