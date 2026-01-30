"""Check missing year data in consolidated papers."""

import pandas as pd
import numpy as np

df = pd.read_csv('data/processed/consolidated_papers_all.csv')

print(f'Total papers: {len(df)}')
print(f'Papers with valid year: {df["year"].notna().sum()}')
print(f'Papers with missing year: {df["year"].isna().sum()}')
print(f'Missing percentage: {df["year"].isna().sum() / len(df) * 100:.1f}%')

print('\n' + '='*70)
print('MISSING YEARS BY SOURCE')
print('='*70)
missing_by_source = df[df['year'].isna()].groupby('source').size().sort_values(ascending=False)
print(missing_by_source)

print('\n' + '='*70)
print('TOTAL PAPERS BY SOURCE')
print('='*70)
total_by_source = df.groupby('source').size().sort_values(ascending=False)
print(total_by_source)

print('\n' + '='*70)
print('MISSING YEAR PERCENTAGE BY SOURCE')
print('='*70)
for source in df['source'].unique():
    total = len(df[df['source'] == source])
    missing = len(df[(df['source'] == source) & (df['year'].isna())])
    pct = (missing / total * 100) if total > 0 else 0
    print(f'{source:.<30} {missing:>4}/{total:<4} ({pct:>5.1f}%)')

print('\n' + '='*70)
print('SAMPLE PAPERS WITH MISSING YEARS')
print('='*70)
missing_samples = df[df['year'].isna()][['source', 'title', 'journal', 'published']].head(10)
for idx, row in missing_samples.iterrows():
    print(f"\nSource: {row['source']}")
    print(f"Title: {row['title'][:80] if pd.notna(row['title']) else 'N/A'}...")
    print(f"Journal: {row['journal'] if pd.notna(row['journal']) else 'N/A'}")
    print(f"Published: {row['published'] if pd.notna(row['published']) else 'N/A'}")
