csv_content1 = """id,name,age
1,Alex,28
2,Bob,35
3,Charlie,22"""

csv_content2 = """id,name,age"""

with open ("valid_data.csv", "w", newline="") as file1:
    file1.write(csv_content1)

with open ("empty_file.csv", "w", newline="") as file2:
    pass

with open ("headers_only.csv", "w", newline="") as file3:
    file3.write(csv_content2)


import csv
import os

def safe_read_csv(file_path):

    # error handling for missing files
    
    if not os.path.exists(file_path):
        return {
            'success': False,
            'error': f"File not found: {file_path}"
        }
 
    # Check for empty CSV files
    
    if os.path.getsize(file_path) == 0:
        return {
            'success': False,
            'error': f"File is empty: {file_path}"
        }
 
    # Try to read and parse the CSV
    
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            columns = reader.fieldnames
 
            if not columns:
                return {
                    'success': False,
                    'error': "CSV file has no headers"
                }
 
            rows = list(reader)
 
            if len(rows) == 0:
                return {
                    'success': False,
                    'error': "CSV file has headers but no data rows"
                }
 
            return {
                'success': True,
                'data': rows,
                'columns': columns,
                'row_count': len(rows)
            }
 
    except PermissionError:
        return {
            'success': False,
            'error': f"Permission denied: {file_path}"
        }
    except UnicodeDecodeError:
        return {
            'success': False,
            'error': f"File encoding error: {file_path}"
        }
    except Exception as e:
        return {
            'success': False,
            'error': f"Unexpected error: {str(e)}"
        }

if __name__ == "__main__":
    # Test with valid file
    result = safe_read_csv("valid_data.csv")
    if result['success']:
        print(f"✓ Successfully read {result['row_count']} rows")
        print(f"  Columns: {result['columns']}")
    else:
        print(f"✗ Error: {result['error']}")

if __name__ == "__main__":
 
    # Test with missing file
    result = safe_read_csv("missing_file.csv")
    if result['success']:
        print(f"✓ Successfully read {result['row_count']} rows")
    else:
        print(f"✗ Error: {result['error']}")

if __name__ == "__main__":

    # Test with empty file
    result = safe_read_csv("empty_file.csv")
    if result['success']:
        print(f"✓ Successfully read {result['row_count']} rows")
    else:
        print(f"✗ Error: {result['error']}")

if __name__ == "__main__":

    # Test with headers only
    result = safe_read_csv("headers_only.csv")
    if result['success']:
        print(f"✓ Successfully read {result['row_count']} rows")
    else:
        print(f"✗ Error: {result['error']}")