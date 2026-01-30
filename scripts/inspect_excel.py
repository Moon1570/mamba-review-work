"""
Inspect Excel workbook: list sheet names and print/save the head of each sheet.
Usage:
    python scripts/inspect_excel.py "all conf papers.xls" --head 5
"""
import sys
from pathlib import Path
import argparse

import pandas as pd


def inspect_excel(path, head=5, sheets=None, out_path=None):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    # Read all sheets or selected
    try:
        if sheets:
            sheet_list = [s.strip() for s in sheets.split(',')]
            data = pd.read_excel(path, sheet_name=sheet_list)
        else:
            data = pd.read_excel(path, sheet_name=None)
    except Exception as e:
        print(f"Error reading Excel file: {e}")
        raise

    lines = []
    lines.append(f"Inspecting: {path}\n")
    lines.append(f"Found sheets: {', '.join(list(data.keys()))}\n")

    for name, df in data.items():
        lines.append(f"---- Sheet: {name} (rows={len(df)}, columns={len(df.columns)}) ----\n")
        if len(df) == 0:
            lines.append("(empty sheet)\n\n")
            continue
        # Show head
        head_df = df.head(head)
        lines.append(head_df.to_csv(index=False))
        lines.append("\n")

    output = "\n".join(lines)

    print(output)

    if out_path:
        out_p = Path(out_path)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(output)
        print(f"Saved inspection to {out_p}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('file', help='Path to Excel file')
    parser.add_argument('--head', type=int, default=5, help='Number of rows to show per sheet')
    parser.add_argument('--sheets', type=str, default=None, help='Comma-separated sheet names to inspect')
    parser.add_argument('--out', type=str, default='results/inspect_summary.txt', help='Output file to save summary')
    args = parser.parse_args()

    inspect_excel(args.file, head=args.head, sheets=args.sheets, out_path=args.out)
