"""
Consolidate all sheets from multi-tab Excel file into single standardized DataFrame.
NO deduplication - preserves all 2,677 records.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import re


def clean_year(year_value):
    """Extract 4-digit year from various formats.
    
    Caps at 2025 to align with OSF protocol date range (2015-2025).
    Papers with 2026+ are 'online first' publications assigned to future issues.
    Handles ISO datetime strings (e.g., "2025-11-20T18:59:57Z").
    """
    if pd.isna(year_value):
        return np.nan
    
    year_str = str(year_value)
    
    # Try parsing as datetime first (for ISO format like "2025-11-20T18:59:57Z")
    try:
        dt = pd.to_datetime(year_str)
        year = dt.year
        # Cap at 2025 per OSF protocol
        if year > 2025:
            return 2025
        return year
    except:
        pass
    
    # Extract 4-digit year using regex
    match = re.search(r'\b(19|20)\d{2}\b', year_str)
    if match:
        year = int(match.group())
        # Cap at 2025 per OSF protocol
        if year > 2025:
            return 2025
        return year
    
    # Try direct conversion
    try:
        year = int(float(year_str))
        if 1900 <= year <= 2025:
            return year
        elif year > 2025:
            # Cap future years at 2025
            return 2025
    except:
        pass
    
    return np.nan


def standardize_doi(doi_value):
    """Clean and standardize DOI format."""
    if pd.isna(doi_value):
        return np.nan
    
    doi_str = str(doi_value).strip()
    
    # Remove common prefixes
    prefixes = ['https://doi.org/', 'http://doi.org/', 'doi:', 'DOI:']
    for prefix in prefixes:
        if doi_str.startswith(prefix):
            doi_str = doi_str[len(prefix):]
    
    return doi_str if doi_str else np.nan


def load_and_standardize_sheet(file_path, sheet_name, column_mapping):
    """Load a sheet and apply column standardization."""
    print(f"  Loading sheet: {sheet_name}")
    
    try:
        df = pd.read_excel(file_path, sheet_name=sheet_name)
        print(f"    Loaded {len(df)} rows")
        
        # Rename columns according to mapping
        df = df.rename(columns=column_mapping)
        
        # Add source column
        df['source'] = sheet_name
        
        # Add record ID
        df['record_id'] = f"{sheet_name}_" + df.index.astype(str)
        
        return df
    
    except Exception as e:
        print(f"    ERROR loading {sheet_name}: {e}")
        return pd.DataFrame()


def consolidate_all_sheets(file_path):
    """
    Main function to consolidate all sheets.
    Returns consolidated DataFrame with all records.
    """
    file_path = Path(file_path)
    
    print(f"\n{'='*60}")
    print(f"Starting Data Consolidation")
    print(f"File: {file_path.name}")
    print(f"{'='*60}\n")
    
    # Define column mappings for each sheet
    mappings = {
        'medpub': {
            'Title': 'title',
            'Authors': 'authors',
            'Publication Year': 'year',
            'Journal/Book': 'journal',
            'DOI': 'doi',
            'PMID': 'pmid',
            'Citation': 'citation',
            'First Author': 'first_author'
        },
        'Taylor and Francis': {
            'Article title': 'title',
            'Authors': 'authors',
            'Volume year': 'year',
            'Journal title': 'journal',
            'DOI': 'doi',
            'Crossref citations (as of 09-Nov-2025)': 'citations'
        },
        'ACM Digital Lib': {
            'Title': 'title',
            'Author': 'authors',
            'Publication Year': 'year',
            'Publication Title': 'journal',
            'DOI': 'doi',
            'Abstract Note': 'abstract',
            'Publisher': 'publisher'
        },
        'IEEE': {
            'Document Title': 'title',
            'Authors': 'authors',
            'Publication Year': 'year',
            'Publication Title': 'journal',
            'DOI': 'doi',
            'Abstract': 'abstract',
            'Article Citation Count': 'citations',
            'Author Keywords': 'keywords'
        },
        'Google Scholar': {
            'Title': 'title',
            'Authors': 'authors',
            'Year': 'year',
            'Source': 'journal',
            'DOI': 'doi',
            'Abstract': 'abstract',
            'Cites': 'citations'
        },
        'CVPR': {
            'Title': 'title',
            'Author': 'authors',
            'Publication Year': 'year',
            'Publication Title': 'journal',
            'DOI': 'doi',
            'Abstract Note': 'abstract'
        },
        'MICCAI': {
            'Title': 'title',
            'Author': 'authors',
            'Publication Year': 'year',
            'Publication Title': 'journal',
            'DOI': 'doi',
            'Abstract Note': 'abstract'
        },
        'NeuralPS': {
            'Title': 'title',
            'Author': 'authors',
            'Publication Year': 'year',
            'Publication Title': 'journal',
            'DOI': 'doi',
            'Abstract Note': 'abstract'
        },
        'Arxiv': {
            'title': 'title',
            'authors': 'authors',
            'published': 'year',  # Will extract year from ISO datetime
            'categories': 'keywords',
            'abstract': 'abstract',
            'id': 'arxiv_id',
            'primary_category': 'category'
        }
    }
    
    # Load and standardize each sheet
    all_dfs = []
    
    for sheet_name, column_mapping in mappings.items():
        df = load_and_standardize_sheet(file_path, sheet_name, column_mapping)
        if not df.empty:
            all_dfs.append(df)
    
    print(f"\n{'='*60}")
    print(f"Merging all sheets...")
    print(f"{'='*60}\n")
    
    # Combine all DataFrames
    consolidated = pd.concat(all_dfs, ignore_index=True, sort=False)
    
    print(f"Total records: {len(consolidated)}")
    print(f"Sources: {consolidated['source'].nunique()}")
    
    # Clean year column
    print("\nCleaning year column...")
    consolidated['year'] = consolidated['year'].apply(clean_year)
    year_valid = consolidated['year'].notna().sum()
    print(f"  Valid years: {year_valid} / {len(consolidated)}")
    
    # Clean DOI column
    print("\nCleaning DOI column...")
    consolidated['doi'] = consolidated['doi'].apply(standardize_doi)
    doi_available = consolidated['doi'].notna().sum()
    print(f"  DOIs available: {doi_available} / {len(consolidated)}")
    
    # Convert citations to numeric where possible
    if 'citations' in consolidated.columns:
        print("\nCleaning citations column...")
        consolidated['citations'] = pd.to_numeric(consolidated['citations'], errors='coerce')
        cites_available = consolidated['citations'].notna().sum()
        print(f"  Citations available: {cites_available} / {len(consolidated)}")
    
    print(f"\n{'='*60}")
    print(f"Consolidation Complete!")
    print(f"{'='*60}\n")
    
    return consolidated


def save_consolidated_data(df, output_dir='data/processed'):
    """Save consolidated data to multiple formats."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"\nSaving consolidated data...")
    
    # Save complete dataset
    output_file = output_dir / 'consolidated_papers_all.csv'
    df.to_csv(output_file, index=False)
    print(f"  Saved: {output_file}")
    
    # Save by source
    source_dir = output_dir / 'papers_by_source'
    source_dir.mkdir(exist_ok=True)
    
    for source in df['source'].unique():
        source_df = df[df['source'] == source]
        source_file = source_dir / f"{source.replace(' ', '_').lower()}.csv"
        source_df.to_csv(source_file, index=False)
        print(f"  Saved: {source_file} ({len(source_df)} records)")
    
    # Save ASReview ready format (title, authors, abstract, keywords)
    asreview_cols = ['title', 'authors', 'abstract', 'keywords', 'year', 'doi']
    asreview_df = df[[col for col in asreview_cols if col in df.columns]].copy()
    asreview_file = output_dir / 'asreview_ready.csv'
    asreview_df.to_csv(asreview_file, index=False)
    print(f"  Saved: {asreview_file} (ASReview format)")
    
    print(f"\nAll files saved successfully!")


def generate_source_summary(df):
    """Generate summary statistics by source."""
    print(f"\n{'='*60}")
    print(f"Source Distribution Summary")
    print(f"{'='*60}\n")
    
    summary = df.groupby('source').agg({
        'record_id': 'count',
        'title': 'count',
        'authors': lambda x: x.notna().sum(),
        'year': lambda x: x.notna().sum(),
        'doi': lambda x: x.notna().sum(),
        'abstract': lambda x: x.notna().sum() if 'abstract' in df.columns else 0,
        'citations': lambda x: x.notna().sum() if 'citations' in df.columns else 0
    }).rename(columns={'record_id': 'total_records'})
    
    summary['percentage'] = (summary['total_records'] / len(df) * 100).round(2)
    summary = summary.sort_values('total_records', ascending=False)
    
    print(summary.to_string())
    print(f"\nTotal: {len(df)} records across {df['source'].nunique()} sources")
    
    return summary


if __name__ == '__main__':
    # File path
    excel_file = 'all conf papers.xls'
    
    # Consolidate all sheets
    df_consolidated = consolidate_all_sheets(excel_file)
    
    # Generate source summary
    summary = generate_source_summary(df_consolidated)
    
    # Save all outputs
    save_consolidated_data(df_consolidated)
    
    # Save summary
    summary.to_csv('results/source_distribution.csv')
    print(f"\nSaved source summary to: results/source_distribution.csv")
