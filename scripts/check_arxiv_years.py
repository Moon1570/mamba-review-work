"""
Quick script to check year distribution in arxiv data.
"""

import pandas as pd
from pathlib import Path

# Load arxiv data
arxiv_file = Path('arxiv_mamba_medical_cs_results.csv')

if not arxiv_file.exists():
    print(f"Error: {arxiv_file} not found!")
    exit(1)

df = pd.read_csv(arxiv_file)

print(f"Total arxiv papers: {len(df)}")
print("\n" + "="*70)
print("YEAR DISTRIBUTION (from 'published' field)")
print("="*70)

# Extract year from published date
df['year'] = pd.to_datetime(df['published']).dt.year

year_counts = df['year'].value_counts().sort_index()
print(year_counts.tail(15))

print("\n" + "="*70)
print("CHECKING FOR 2026 PAPERS")
print("="*70)

papers_2026 = df[df['year'] == 2026]
print(f"\nFound {len(papers_2026)} papers from 2026")

if len(papers_2026) > 0:
    print("\nAll 2026 papers:")
    for idx, row in papers_2026.iterrows():
        print(f"\nID: {row['id']}")
        print(f"Published: {row['published']}")
        print(f"Title: {row['title'][:100]}...")
        print(f"Link: {row['abstract_link']}")

print("\n" + "="*70)
print("CHECKING FOR FUTURE DATES (after Nov 22, 2025)")
print("="*70)

df['pub_date'] = pd.to_datetime(df['published'])
future_papers = df[df['pub_date'] > '2025-11-22']
print(f"\nFound {len(future_papers)} papers with future dates")

if len(future_papers) > 0:
    print("\nFuture papers:")
    for idx, row in future_papers.head(20).iterrows():
        print(f"\nID: {row['id']}")
        print(f"Published: {row['published']}")
        print(f"Title: {row['title'][:80]}...")
