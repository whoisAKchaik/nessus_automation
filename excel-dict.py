import pandas as pd
import json
def read_excel_to_dict(file_path):
    """
    Read Excel and convert to clean dictionary format
    Handles both single and multiple sheets
    """
    # Read Excel (None reads all sheets)
    excel_data = pd.read_excel(file_path, sheet_name=None)
    
    # If it has multiple sheets (dictionary of dataframes), convert each dataframe of each sheet to dict
    if isinstance(excel_data, dict):
        # Multiple sheets - return dict with sheet names as keys
        result = {}
        for sheet_name, df in excel_data.items():
            result[sheet_name] = df.to_dict('records')
        return result
    else:
        # Single sheet - return list of dicts directly
        return excel_data.to_dict('records')

# Usage
assets = read_excel_to_dict('test-sheet.xlsx')

# Handle both single sheet (list) and multiple sheets (dict)
if isinstance(assets, dict):
    # Multiple sheets
    print(f"Found {len(assets)} sheets: {list(assets.keys())}")
    # # Print first row from first sheet
    # first_sheet = list(assets.keys())[0]
    # if assets[first_sheet]:
    #     print(f"\nFirst row from '{first_sheet}':")
    #     print(assets[first_sheet][0])

    # print(assets)
    # open('assets.json', 'w').write(json.dumps(assets, indent=4))
    # print(assets['Appliances'][3]['Username'])

    for asset in list(assets.keys()):
        print(asset)
        for item in assets[asset]:
            print(item['Username'])
            print(item['Password'])
else:
    # Single sheet
    print(f"Found single sheet with {len(assets)} rows")
    # if len(assets) > 1:
    #     print("\nRow 1:")
    #     print(assets[1])
    open('single_sheet_assets.json', 'w').write(json.dumps(assets, indent=4))