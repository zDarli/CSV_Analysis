import csv
import os

def read_csv_files(file_paths):
    rows = []
    for path in file_paths:
        if not os.path.exists(path):
            print(f"Error: file does not exist: {path}")
            exit(1)
        with open(path,"r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(row)
    return rows