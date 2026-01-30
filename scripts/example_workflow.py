"""
Example script showing how to use the systematic review tools.
This demonstrates a complete workflow from loading to visualization.
"""

import pandas as pd
from pathlib import Path

# Add scripts directory to path
import sys
sys.path.append('scripts')

from data_loader import PaperDataLoader, merge_datasets
from data_cleaning import PaperDataCleaner
from eda_utils import (
    get_publication_trends,
    get_top_journals,
    extract_keywords_frequency,
    get_dataset_overview
)
from visualization import (
    plot_publication_trends,
    plot_top_journals,
    plot_keyword_frequency,
    create_prisma_diagram
)


def main():
    """
    Main workflow for systematic review analysis.
    """
    print("=" * 60)
    print("Systematic Review Analysis Pipeline")
    print("=" * 60)
    
    # Step 1: Load data
    print("\n1. Loading data...")
    # Replace with your actual data file
    data_path = 'data/raw/papers.csv'
    
    if not Path(data_path).exists():
        print(f"Data file not found: {data_path}")
        print("Please add your paper data to data/raw/ directory")
        return
    
    loader = PaperDataLoader(data_path)
    df = loader.load_csv()
    print(f"   Loaded {len(df)} papers")
    
    # Step 2: Clean data
    print("\n2. Cleaning data...")
    cleaner = PaperDataCleaner(df)
    
    # Remove duplicates
    cleaner.remove_duplicates_by_doi()
    cleaner.remove_duplicates_by_title()
    
    # Clean year column
    cleaner.clean_year_column()
    
    # Remove papers missing essential fields
    cleaner.remove_missing_essential_fields(['title'])
    
    df_clean = cleaner.df
    print(f"   {len(df_clean)} papers after cleaning")
    
    # Step 3: Analysis
    print("\n3. Running analysis...")
    
    # Overview
    overview = get_dataset_overview(df_clean)
    print(f"   Date range: {overview.get('date_range')}")
    
    # Publication trends
    trends = get_publication_trends(df_clean)
    print(f"   Years covered: {len(trends)}")
    
    # Top journals
    top_journals = get_top_journals(df_clean, top_n=5)
    print(f"   Top journal: {top_journals.iloc[0]['journal']}")
    
    # Keywords
    if 'keywords' in df_clean.columns:
        keywords = extract_keywords_frequency(df_clean, top_n=10)
        print(f"   Extracted {len(keywords)} top keywords")
    
    # Step 4: Generate visualizations
    print("\n4. Generating visualizations...")
    
    # Create figures directory
    Path('figures').mkdir(exist_ok=True)
    
    # Publication trends
    plot_publication_trends(df_clean, output_path='figures/publication_trends.png')
    
    # Top journals
    plot_top_journals(df_clean, top_n=10, output_path='figures/top_journals.png')
    
    # Keywords (if available)
    if 'keywords' in df_clean.columns:
        plot_keyword_frequency(df_clean, top_n=15, output_path='figures/keywords.png')
    
    # PRISMA diagram (update with your actual numbers)
    prisma_stages = {
        'identification': len(df),
        'removed_duplicates': len(df) - len(df_clean),
        'screening': len(df_clean),
        'excluded_screening': 0,
        'eligibility': len(df_clean),
        'excluded_eligibility': 0,
        'included': len(df_clean)
    }
    create_prisma_diagram(prisma_stages, output_path='figures/prisma_diagram.png')
    
    # Step 5: Save results
    print("\n5. Saving results...")
    
    # Create results directory
    Path('results').mkdir(exist_ok=True)
    Path('data/processed').mkdir(parents=True, exist_ok=True)
    
    # Save cleaned data
    df_clean.to_csv('data/processed/papers_cleaned.csv', index=False)
    print("   Saved: data/processed/papers_cleaned.csv")
    
    # Save top journals
    top_journals.to_csv('results/top_journals.csv', index=False)
    print("   Saved: results/top_journals.csv")
    
    # Save keywords
    if 'keywords' in df_clean.columns:
        keywords.to_csv('results/keywords.csv', index=False)
        print("   Saved: results/keywords.csv")
    
    print("\n" + "=" * 60)
    print("Analysis complete! Check the figures/ and results/ directories.")
    print("=" * 60)


if __name__ == '__main__':
    main()
