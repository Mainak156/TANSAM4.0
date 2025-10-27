import csv
import json
import sqlite3
import pandas as pd

class FileToJsonConverter:
    """
    A class to convert various file formats (CSV, TSV, Excel,
    SQLite, JSONL) into a single, well-structured JSON file.
    """

    def convert_csv_to_json(self, input_path, output_path, delimiter=','):
        """
        Converts a CSV or TSV file to a JSON file (a list of objects).

        :param input_path: Path to the input .csv or .tsv file.
        :param output_path: Path to the desired output .json file.
        :param delimiter: ',' for CSV, '\t' for TSV.
        """
        print(f"Converting {input_path} to {output_path}...")
        data = []
        try:
            with open(input_path, mode='r', encoding='utf-8') as file:
                reader = csv.DictReader(file, delimiter=delimiter)
                for row in reader:
                    data.append(row)
            
            with open(output_path, mode='w', encoding='utf-8') as json_file:
                json.dump(data, json_file, indent=4)
            
            print(f"Successfully converted CSV/TSV to {output_path}\n")

        except FileNotFoundError:
            print(f"Error: Input file not found at {input_path}\n")
        except Exception as e:
            print(f"An error occurred during CSV conversion: {e}\n")

    def convert_excel_to_json(self, input_path, output_path):
        """
        Converts an Excel file (.xls or .xlsx) to a JSON file.
        Each sheet becomes a key in the main JSON object.
        """
        print(f"Converting {input_path} to {output_path}...")
        try:
            # Read all sheets into a dictionary of DataFrames
            excel_data = pd.read_excel(input_path, sheet_name=None)
            all_sheets_data = {}

            for sheet_name, df in excel_data.items():
                # Convert DataFrame to a list of records (dicts)
                all_sheets_data[sheet_name] = df.to_dict(orient='records')
            
            with open(output_path, mode='w', encoding='utf-8') as json_file:
                json.dump(all_sheets_data, json_file, indent=4)
                
            print(f"Successfully converted Excel to {output_path}\n")

        except FileNotFoundError:
            print(f"Error: Input file not found at {input_path}\n")
        except Exception as e:
            print(f"An error occurred during Excel conversion: {e}\n")

    def convert_sqlite_to_json(self, input_path, output_path):
        """
        Converts a SQLite database file (.db) to a JSON file.
        Each table becomes a key in the main JSON object.
        """
        print(f"Converting {input_path} to {output_path}...")
        conn = None
        try:
            conn = sqlite3.connect(input_path)
            # This makes the cursor return rows as dictionaries
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()

            # 1. Get all table names
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = [row['name'] for row in cursor.fetchall() 
                      if row['name'] != 'sqlite_sequence'] # Exclude internal tables

            all_db_data = {}

            # 2. Dump each table
            for table_name in tables:
                print(f"  - Dumping table: {table_name}")
                cursor.execute(f"SELECT * FROM {table_name}")
                rows = cursor.fetchall()
                # Convert list of sqlite3.Row objects to list of plain dicts
                all_db_data[table_name] = [dict(row) for row in rows]
            
            with open(output_path, mode='w', encoding='utf-8') as json_file:
                json.dump(all_db_data, json_file, indent=4)
            
            print(f"Successfully converted SQLite DB to {output_path}\n")

        except sqlite3.Error as e:
            print(f"A SQLite error occurred: {e}\n")
        except Exception as e:
            print(f"An error occurred during SQLite conversion: {e}\n")
        finally:
            if conn:
                conn.close()

    def convert_jsonl_to_json(self, input_path, output_path):
        """
        Converts a JSONL file (.jsonl) to a standard JSON file.
        (Interpreting 'NoSQL' as a JSONL dump).
        
        :param input_path: Path to the input .jsonl file.
        :param output_path: Path to the desired output .json file.
        """
        print(f"Converting {input_path} to {output_path}...")
        data = []
        try:
            with open(input_path, mode='r', encoding='utf-8') as file:
                for line in file:
                    # Strip whitespace and check if line is not empty
                    line = line.strip()
                    if line:
                        data.append(json.loads(line))
            
            with open(output_path, mode='w', encoding='utf-8') as json_file:
                json.dump(data, json_file, indent=4)
                
            print(f"Successfully converted JSONL to {output_path}\n")

        except FileNotFoundError:
            print(f"Error: Input file not found at {input_path}\n")
        except json.JSONDecodeError as e:
            print(f"Error decoding JSON on one of the lines: {e}\n")
        except Exception as e:
            print(f"An error occurred during JSONL conversion: {e}\n")