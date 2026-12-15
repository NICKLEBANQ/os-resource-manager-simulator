import csv
import os

def get_int(prompt, min_val=0, max_val=None):
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("Error: Input cannot be empty.")
            continue
        try:
            val = int(raw)
            if val < min_val:
                print(f"Error: Value must be >= {min_val}.")
                continue
            if max_val is not None and val > max_val:
                print(f"Error: Value must be <= {max_val}.")
                continue
            return val
        except ValueError:
            print("Error: Please enter a valid integer.")

def get_int_list(prompt, min_val=0, exact_len=None):
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("Error: Input cannot be empty.")
            continue
        try:
            parts = [int(x) for x in raw.replace(",", " ").split()]
            if not parts:
                print("Error: Enter at least one number.")
                continue
            if exact_len is not None and len(parts) != exact_len:
                print(f"Error: Expected exactly {exact_len} numbers.")
                continue
            if any(x < min_val for x in parts):
                print(f"Error: All values must be >= {min_val}.")
                continue
            return parts
        except ValueError:
            print("Error: Please enter space- or comma-separated integers.")

def get_nonempty_str(prompt):
    while True:
        raw = input(prompt).strip()
        if raw:
            return raw
        print("Error: Input cannot be empty.")

def load_csv_rows(filepath):
    if not os.path.exists(filepath):
        print(f"Error: File '{filepath}' not found.")
        return None
    rows = []
    with open(filepath, mode="r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            cleaned = [cell.strip() for cell in row if cell.strip()]
            if cleaned and not cleaned[0].startswith("#"):
                rows.append(cleaned)
    return rows