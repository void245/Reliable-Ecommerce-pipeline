from src.pipeline import run_pipeline

FILE_PATH = "data/olist_orders_dataset.csv"

run_pipeline(file_path=FILE_PATH, batch_size=1000)