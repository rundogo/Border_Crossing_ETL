from extractData import extract_batch
from loadData import load_to_postgresql

extracted_data = extract_batch()
load_to_postgresql(extracted_data)