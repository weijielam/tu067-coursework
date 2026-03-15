'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA2
'''

import csv

def csv_to_list(file_path):    
    # Open file
    try:
        with open(file_path, "r", newline='', encoding='utf-8') as file:
            # Convert CSV to list of dict objects
            reader = csv.DictReader(file)
            data = list(reader)
        return data
    except Exception as e:
        print(f"Error opening CSV file at {file_path}: {e}")

# Write CSV row to next line of file
def add_row(file_path, row):
    try:
        with open(file_path, "a", newline="", encoding="utf-8") as file:
            print("ROW:",row)
            writer = csv.writer(file)
            writer.writerow(row)
    except Exception as e:
        print(f"Error saving CSV file at {file_path} for row: {row}: {e}")
