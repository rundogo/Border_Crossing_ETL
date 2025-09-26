from prefect import flow, task
from src.extractData import extract_batch
from src.loadData import load_to_postgresql

@flow
def BorderDataFlow():
    extracted_data = extract_batch()
    load_to_postgresql(extracted_data)

if __name__ == "__main__":
    BorderDataFlow()