"""Check all Excel sheets for 2026 papers."""

import pandas as pd
import re

xl = pd.ExcelFile('all conf papers.xls')

print('Checking all sheets for year 2026...\n')
print('='*80)

for sheet_name in xl.sheet_names:
    print(f'\nChecking: {sheet_name}')
    df = pd.read_excel(xl, sheet_name=sheet_name)
    
    # Check all columns for 2026
    found_2026 = False
    for col in df.columns:
        try:
            # Look for 2026 in the data
            mask = df[col].astype(str).str.contains('2026', na=False, case=False)
            if mask.any():
                count = mask.sum()
                print(f'  ✗ Column "{col}": {count} entries with 2026')
                found_2026 = True
                
                # Show samples
                samples = df[mask][[col]].head(5)
                for idx, row in samples.iterrows():
                    print(f'      Row {idx}: {row[col]}')
        except:
            pass
    
    if not found_2026:
        print(f'  ✓ No 2026 entries')

print('\n' + '='*80)
