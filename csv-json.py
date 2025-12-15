import csv
import json

try:
    with open('Remediation.csv', mode='r', newline='', encoding='utf-8') as csvfile:
        # Handle multiline fields properly
        reader = csv.DictReader(csvfile)
        data = list(reader)
    
    print(f"Read {len(data)} rows from CSV")
    
    if len(data) == 0:
        print("Warning: No data found in CSV file")
    else:
        with open('output.json', mode='w', encoding='utf-8') as jsonfile:
            json.dump(data, jsonfile, indent=4, ensure_ascii=False)
        
        print(f"Successfully converted {len(data)} rows to output.json")
    
except FileNotFoundError:
    print("Error: Remediation.csv not found")
except Exception as e:
    import traceback
    print(f"Error: {e}")
    traceback.print_exc()