"""
Generate comprehensive Excel report with all metrics and statistics.
"""

import pandas as pd
from pathlib import Path
from datetime import datetime


def create_executive_summary(df):
    """Create executive summary sheet."""
    summary_data = {
        'Metric': [
            'Total Papers (All Sources)',
            'Number of Sources',
            'Date of Analysis',
            'Year Range',
            'Papers with DOI',
            'Papers with Abstract',
            'Papers with Keywords',
            'Papers with Citations',
            'Unique Journals/Venues',
            'Average Authors per Paper',
            'Most Productive Source',
            'Estimated Duplicates (DOI-based)',
        ],
        'Value': [
            len(df),
            df['source'].nunique(),
            datetime.now().strftime('%Y-%m-%d'),
            f"{int(df['year'].min())} - {int(df['year'].max())}" if df['year'].notna().any() else 'N/A',
            df['doi'].notna().sum(),
            df['abstract'].notna().sum() if 'abstract' in df.columns else 0,
            df['keywords'].notna().sum() if 'keywords' in df.columns else 0,
            df['citations'].notna().sum() if 'citations' in df.columns else 0,
            df['journal'].nunique() if 'journal' in df.columns else 0,
            f"{df['authors'].apply(lambda x: len(str(x).split(';')) if pd.notna(x) else 0).mean():.1f}",
            df['source'].value_counts().index[0],
            'See Duplicates sheet',
        ]
    }
    
    return pd.DataFrame(summary_data)


def load_all_results(results_dir='results'):
    """Load all generated result files."""
    results_dir = Path(results_dir)
    
    results = {}
    
    # Load each result file
    files = {
        'source_dist': 'source_distribution.csv',
        'temporal': 'temporal_analysis.csv',
        'temporal_by_source': 'temporal_by_source.csv',
        'journals': 'journal_analysis.csv',
        'citations': 'citation_analysis.csv',
        'top_cited': 'top_cited_papers.csv',
        'author_stats': 'author_statistics.csv',
        'author_dist': 'author_distribution.csv',
        'keywords': 'keyword_analysis.csv',
        'quality_by_source': 'data_quality_by_source.csv',
        'field_coverage': 'field_coverage.csv',
        'dup_summary': 'potential_duplicates_summary.csv',
        'doi_dups': 'doi_duplicate_records.csv'
    }
    
    for key, filename in files.items():
        filepath = results_dir / filename
        if filepath.exists():
            results[key] = pd.read_csv(filepath)
        else:
            results[key] = pd.DataFrame()
    
    return results


def generate_excel_report(output_file='results/systematic_review_statistics.xlsx'):
    """Generate comprehensive Excel report with all statistics."""
    print(f"\n{'='*60}")
    print("GENERATING COMPREHENSIVE EXCEL REPORT")
    print(f"{'='*60}\n")
    
    # Load consolidated data
    df = pd.read_csv('data/processed/consolidated_papers_all.csv')
    
    # Load all results
    results = load_all_results()
    
    # Create executive summary
    exec_summary = create_executive_summary(df)
    
    # Create Excel writer
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        # Sheet 1: Executive Summary
        exec_summary.to_excel(writer, sheet_name='Executive Summary', index=False)
        print("  Added sheet: Executive Summary")
        
        # Sheet 2: Source Distribution
        if not results['source_dist'].empty:
            results['source_dist'].to_excel(writer, sheet_name='Source Distribution', index=False)
            print("  Added sheet: Source Distribution")
        
        # Sheet 3: Temporal Analysis
        if not results['temporal'].empty:
            results['temporal'].to_excel(writer, sheet_name='Temporal Analysis', index=False)
            print("  Added sheet: Temporal Analysis")
        
        if not results['temporal_by_source'].empty:
            results['temporal_by_source'].to_excel(writer, sheet_name='Temporal by Source')
            print("  Added sheet: Temporal by Source")
        
        # Sheet 4: Journal Analysis
        if not results['journals'].empty:
            results['journals'].to_excel(writer, sheet_name='Top Journals', index=False)
            print("  Added sheet: Top Journals")
        
        # Sheet 5: Citation Analysis
        if not results['citations'].empty:
            results['citations'].to_excel(writer, sheet_name='Citation Statistics')
            print("  Added sheet: Citation Statistics")
        
        if not results['top_cited'].empty:
            # Limit to top 50 for Excel
            results['top_cited'].head(50).to_excel(writer, sheet_name='Top Cited Papers', index=False)
            print("  Added sheet: Top Cited Papers")
        
        # Sheet 6: Author Analysis
        if not results['author_stats'].empty:
            results['author_stats'].to_excel(writer, sheet_name='Author Statistics', index=False)
            print("  Added sheet: Author Statistics")
        
        if not results['author_dist'].empty:
            results['author_dist'].to_excel(writer, sheet_name='Author Distribution', index=False)
            print("  Added sheet: Author Distribution")
        
        # Sheet 7: Keyword Analysis
        if not results['keywords'].empty:
            results['keywords'].head(100).to_excel(writer, sheet_name='Top Keywords', index=False)
            print("  Added sheet: Top Keywords")
        
        # Sheet 8: Data Quality
        if not results['quality_by_source'].empty:
            results['quality_by_source'].to_excel(writer, sheet_name='Data Quality', index=False)
            print("  Added sheet: Data Quality")
        
        if not results['field_coverage'].empty:
            results['field_coverage'].to_excel(writer, sheet_name='Field Coverage', index=False)
            print("  Added sheet: Field Coverage")
        
        # Sheet 9: Potential Duplicates
        if not results['dup_summary'].empty:
            results['dup_summary'].to_excel(writer, sheet_name='Duplicate Summary')
            print("  Added sheet: Duplicate Summary")
        
        if not results['doi_dups'].empty:
            # Limit to first 1000 for Excel performance
            results['doi_dups'].head(1000).to_excel(writer, sheet_name='DOI Duplicates', index=False)
            print("  Added sheet: DOI Duplicates (first 1000)")
    
    print(f"\n{'='*60}")
    print(f"Excel report generated successfully!")
    print(f"Saved to: {output_path}")
    print(f"{'='*60}\n")
    
    return output_path


def generate_markdown_summary(df, output_file='results/executive_summary.md'):
    """Generate markdown executive summary."""
    print("Generating Markdown summary...")
    
    # Calculate key metrics
    total_papers = len(df)
    sources = df['source'].nunique()
    year_range = f"{int(df['year'].min())} - {int(df['year'].max())}" if df['year'].notna().any() else 'N/A'
    top_source = df['source'].value_counts().iloc[0]
    top_source_name = df['source'].value_counts().index[0]
    
    # Create markdown content
    md_content = f"""# Systematic Review - Executive Summary

**Analysis Date:** {datetime.now().strftime('%Y-%m-%d')}

## Overview

This systematic review consolidates papers from multiple sources focusing on Mamba/State Space Models in Medical Imaging and related applications.

## Key Statistics

- **Total Papers Collected:** {total_papers:,} (before deduplication)
- **Number of Sources:** {sources}
- **Year Range:** {year_range}
- **Largest Source:** {top_source_name} ({top_source:,} papers, {top_source/total_papers*100:.1f}%)

## Data Completeness

| Field | Available | Percentage |
|-------|-----------|------------|
"""
    
    fields = ['title', 'authors', 'year', 'doi', 'abstract', 'keywords', 'citations']
    for field in fields:
        if field in df.columns:
            count = df[field].notna().sum()
            pct = count / total_papers * 100
            md_content += f"| {field.title()} | {count:,} | {pct:.1f}% |\n"
    
    md_content += f"""
## Source Distribution

| Source | Papers | Percentage |
|--------|--------|------------|
"""
    
    for source, count in df['source'].value_counts().items():
        pct = count / total_papers * 100
        md_content += f"| {source} | {count:,} | {pct:.1f}% |\n"
    
    md_content += f"""
## Temporal Distribution

- **Earliest Paper:** {int(df['year'].min()) if df['year'].notna().any() else 'N/A'}
- **Latest Paper:** {int(df['year'].max()) if df['year'].notna().any() else 'N/A'}
- **Peak Year:** {int(df['year'].mode()[0]) if df['year'].notna().any() else 'N/A'} ({df[df['year'] == df['year'].mode()[0]].shape[0] if df['year'].notna().any() else 0} papers)

## Next Steps

1. **Deduplication:** Use ASReview to identify and remove duplicates
   - Import file: `data/processed/asreview_ready.csv`
   - Estimated unique papers: ~{int(total_papers * 0.7)} (rough estimate)

2. **Screening:** Title/abstract screening in ASReview

3. **Full-Text Assessment:** Review selected papers

4. **Data Extraction:** Extract relevant information from included papers

## Files Generated

- **Consolidated Data:** `data/processed/consolidated_papers_all.csv`
- **Statistics:** All CSV files in `results/` directory
- **Visualizations:** All charts in `figures/` directory
- **Comprehensive Report:** `results/systematic_review_statistics.xlsx`

## Notes

- All {total_papers:,} records preserved (no deduplication performed)
- Citation data available from: Google Scholar, IEEE, Taylor & Francis
- Ready for import into ASReview for screening

---

*Report generated by mamba-review-work analysis pipeline*
"""
    
    # Save markdown file
    output_path = Path(output_file)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(md_content)
    
    print(f"  Saved: {output_path}")
    
    return output_path


if __name__ == '__main__':
    # Load data
    df = pd.read_csv('data/processed/consolidated_papers_all.csv')
    
    # Generate Excel report
    generate_excel_report()
    
    # Generate Markdown summary
    generate_markdown_summary(df)
    
    print("\nAll reports generated successfully!")
