from static_data_generation.FileToJsonConverter import FileToJsonConverter
import pandas as pd
import sqlite3

# 1. Create dummy files to test with
def create_dummy_files():
    print("Creating dummy files for testing...")
    # CSV
    with open('data.csv', 'w', newline='') as f:
        f.write('id,name,value\n1,Alice,100\n2,Bob,200')
    # TSV
    with open('data.tsv', 'w', newline='') as f:
        f.write('id\tname\tvalue\n1\tCharlie\t300\n2\tDavid\t400')
    # Excel (requires pandas/openpyxl)
    with pd.ExcelWriter('data.xlsx') as writer:
        pd.DataFrame([{'id': 1, 'item': 'apple'}]).to_excel(writer, sheet_name='Fruit', index=False)
        pd.DataFrame([{'id': 1, 'item': 'car'}]).to_excel(writer, sheet_name='Vehicles', index=False)
    # SQLite
    conn = sqlite3.connect('data.db')
    conn.execute("CREATE TABLE users (id INT, name TEXT)")
    conn.execute("INSERT INTO users (id, name) VALUES (1, 'Eve')")
    conn.execute("CREATE TABLE products (sku TEXT, price REAL)")
    conn.execute("INSERT INTO products (sku, price) VALUES ('A123', 99.99)")
    conn.commit()
    conn.close()
    # JSONL
    with open('data.jsonl', 'w') as f:
        f.write('{"id": 1, "log": "User logged in"}\n')
        f.write('{"id": 2, "log": "Data processed"}\n')
    print("Dummy files created.\n")

# --- Main execution ---
if __name__ == "__main__":
    create_dummy_files()

    # Initialize the converter
    converter = FileToJsonConverter()

    # --- Run conversions ---

    # 1. Convert CSV
    converter.convert_csv_to_json('data.csv', 'output.csv.json', delimiter=',')
    
    # 2. Convert TSV (for 'Time Series' or tabular data)
    converter.convert_csv_to_json('data.tsv', 'output.tsv.json', delimiter='\t')

    # 3. Convert Excel (XLS or XLSX)
    converter.convert_excel_to_json('data.xlsx', 'output.excel.json')

    # 4. Convert SQLite (for 'SQL')
    converter.convert_sqlite_to_json('data.db', 'output.sqlite.json')

    # 5. Convert JSONL (for 'NoSQL')
    converter.convert_jsonl_to_json('data.jsonl', 'output.jsonl.json')

    print("--- All conversions complete! Check the 'output.*.json' files. ---")