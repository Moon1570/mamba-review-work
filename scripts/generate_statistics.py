"""
Generate comprehensive statistical reports from consolidated data.
"""

import pandas as pd
import numpy as np
from pathlib import Path
from collections import Counter
import re


def load_consolidated_data(file_path='data/processed/consolidated_papers_all.csv'):
    """Load the consolidated dataset."""
    return pd.read_csv(file_path)


def generate_overall_statistics(df):
    """Generate overall statistics."""
    print(f"\n{'='*60}")
    print("Generating Overall Statistics")
    print(f"{'='*60}\n")
    
    stats = {
        'total_papers': len(df),
        'total_sources': df['source'].nunique(),
        'year_range': f"{int(df['year'].min())} - {int(df['year'].max())}" if df['year'].notna().any() else 'N/A',
        'papers_with_doi': df['doi'].notna().sum(),
        'papers_with_abstract': df['abstract'].notna().sum() if 'abstract' in df.columns else 0,
        'papers_with_keywords': df['keywords'].notna().sum() if 'keywords' in df.columns else 0,
        'papers_with_citations': df['citations'].notna().sum() if 'citations' in df.columns else 0,
        'unique_journals': df['journal'].nunique() if 'journal' in df.columns else 0,
    }
    
    stats_df = pd.DataFrame.from_dict(stats, orient='index', columns=['value'])
    stats_df.index.name = 'metric'
    
    print(stats_df.to_string())
    return stats_df


def analyze_temporal_trends(df):
    """Analyze publication trends over time."""
    print(f"\n{'='*60}")
    print("Analyzing Temporal Trends")
    print(f"{'='*60}\n")
    
    # Overall trends
    year_counts = df['year'].value_counts().sort_index()
    year_df = pd.DataFrame({
        'year': year_counts.index,
        'count': year_counts.values,
        'cumulative': year_counts.values.cumsum()
    })
    
    # By source
    year_source = df.groupby(['year', 'source']).size().reset_index(name='count')
    year_source_pivot = year_source.pivot(index='year', columns='source', values='count').fillna(0)
    
    print(f"Year range: {int(df['year'].min())} - {int(df['year'].max())}")
    print(f"Papers per year (last 5 years):\n{year_df.tail().to_string()}")
    
    return year_df, year_source_pivot


def analyze_journals(df, top_n=50):
    """Analyze journal/venue distribution."""
    print(f"\n{'='*60}")
    print(f"Analyzing Top {top_n} Journals")
    print(f"{'='*60}\n")
    
    if 'journal' not in df.columns or df['journal'].isna().all():
        print("No journal data available")
        return pd.DataFrame()
    
    journal_counts = df['journal'].value_counts().head(top_n)
    journal_df = pd.DataFrame({
        'journal': journal_counts.index,
        'count': journal_counts.values,
        'percentage': (journal_counts.values / len(df) * 100).round(2)
    })
    
    print(f"Top 10 Journals:\n{journal_df.head(10).to_string()}")
    print(f"\nTotal unique journals: {df['journal'].nunique()}")
    
    return journal_df


def analyze_citations(df):
    """Analyze citation metrics."""
    print(f"\n{'='*60}")
    print("Analyzing Citation Metrics")
    print(f"{'='*60}\n")
    
    if 'citations' not in df.columns:
        print("No citation data available")
        return pd.DataFrame(), pd.DataFrame()
    
    # Citation statistics by source
    citation_stats = df[df['citations'].notna()].groupby('source')['citations'].agg([
        ('count', 'count'),
        ('mean', 'mean'),
        ('median', 'median'),
        ('max', 'max'),
        ('total', 'sum')
    ]).round(2)
    
    print("Citation statistics by source:")
    print(citation_stats.to_string())
    
    # Top cited papers
    top_cited = df[df['citations'].notna()].nlargest(20, 'citations')[
        ['title', 'authors', 'year', 'citations', 'source']
    ]
    
    print(f"\nTop 10 most cited papers:")
    print(top_cited.head(10)[['title', 'citations', 'year']].to_string())
    
    return citation_stats, top_cited


def analyze_authors(df):
    """Analyze author statistics."""
    print(f"\n{'='*60}")
    print("Analyzing Author Statistics")
    print(f"{'='*60}\n")
    
    # Count authors per paper
    def count_authors(authors_str):
        if pd.isna(authors_str):
            return 0
        # Split by common delimiters
        authors = re.split(r'[;,]|and', str(authors_str))
        return len([a for a in authors if a.strip()])
    
    df['author_count'] = df['authors'].apply(count_authors)
    
    author_stats = pd.DataFrame({
        'metric': [
            'Mean authors per paper',
            'Median authors per paper',
            'Max authors per paper',
            'Single-author papers',
            'Multi-author papers',
            'Papers with author data'
        ],
        'value': [
            df['author_count'].mean().round(2),
            df['author_count'].median(),
            df['author_count'].max(),
            (df['author_count'] == 1).sum(),
            (df['author_count'] > 1).sum(),
            (df['author_count'] > 0).sum()
        ]
    })
    
    print(author_stats.to_string())
    
    # Author count distribution
    author_dist = df['author_count'].value_counts().sort_index()
    author_dist_df = pd.DataFrame({
        'num_authors': author_dist.index,
        'num_papers': author_dist.values
    })
    
    return author_stats, author_dist_df


def analyze_keywords(df, top_n=50):
    """Analyze keyword frequencies."""
    print(f"\n{'='*60}")
    print(f"Analyzing Top {top_n} Keywords")
    print(f"{'='*60}\n")
    
    if 'keywords' not in df.columns or df['keywords'].isna().all():
        print("No keyword data available")
        return pd.DataFrame()
    
    # Extract all keywords
    all_keywords = []
    for keywords in df['keywords'].dropna():
        kw_list = re.split(r'[;,\|]', str(keywords))
        kw_list = [kw.strip().lower() for kw in kw_list if kw.strip()]
        all_keywords.extend(kw_list)
    
    keyword_counts = Counter(all_keywords).most_common(top_n)
    keyword_df = pd.DataFrame(keyword_counts, columns=['keyword', 'count'])
    keyword_df['percentage'] = (keyword_df['count'] / len(df) * 100).round(2)
    
    print(f"Top 20 Keywords:\n{keyword_df.head(20).to_string()}")
    print(f"\nTotal unique keywords: {len(set(all_keywords))}")
    
    return keyword_df


def analyze_data_quality(df):
    """Analyze data completeness and quality."""
    print(f"\n{'='*60}")
    print("Analyzing Data Quality")
    print(f"{'='*60}\n")
    
    # Field completeness by source
    fields = ['title', 'authors', 'year', 'doi', 'journal', 'abstract', 'keywords', 'citations']
    available_fields = [f for f in fields if f in df.columns]
    
    completeness = []
    for source in df['source'].unique():
        source_df = df[df['source'] == source]
        row = {'source': source, 'total_records': len(source_df)}
        
        for field in available_fields:
            count = source_df[field].notna().sum()
            percentage = (count / len(source_df) * 100).round(1)
            row[f'{field}_count'] = count
            row[f'{field}_pct'] = percentage
        
        completeness.append(row)
    
    completeness_df = pd.DataFrame(completeness)
    
    # Overall completeness
    overall_completeness = pd.DataFrame({
        'field': available_fields,
        'available': [df[f].notna().sum() for f in available_fields],
        'percentage': [(df[f].notna().sum() / len(df) * 100).round(2) for f in available_fields]
    })
    
    print("Overall field completeness:")
    print(overall_completeness.to_string())
    
    return completeness_df, overall_completeness


def identify_potential_duplicates(df):
    """Identify potential duplicates (informational only)."""
    print(f"\n{'='*60}")
    print("Identifying Potential Duplicates")
    print(f"{'='*60}\n")
    
    duplicates_info = {}
    
    # DOI-based potential duplicates
    if 'doi' in df.columns:
        doi_dups = df[df['doi'].notna()].groupby('doi').filter(lambda x: len(x) > 1)
        duplicates_info['doi_duplicates'] = len(doi_dups)
        duplicates_info['unique_dois_with_dups'] = doi_dups['doi'].nunique()
        print(f"Papers with same DOI across sources: {len(doi_dups)}")
        print(f"Unique DOIs appearing multiple times: {doi_dups['doi'].nunique()}")
    
    # Title-based approximate duplicates (same first 50 chars)
    df['title_short'] = df['title'].astype(str).str.lower().str[:50]
    title_dups = df.groupby('title_short').filter(lambda x: len(x) > 1)
    duplicates_info['potential_title_duplicates'] = len(title_dups)
    print(f"Papers with similar titles: {len(title_dups)}")
    
    duplicates_info['total_records'] = len(df)
    duplicates_info['estimated_unique_after_dedup'] = len(df) - duplicates_info.get('doi_duplicates', 0) // 2
    
    print(f"\nEstimated unique papers after deduplication: {duplicates_info['estimated_unique_after_dedup']}")
    
    # Create duplicate report
    dup_report = pd.DataFrame.from_dict(duplicates_info, orient='index', columns=['count'])
    
    return dup_report, doi_dups if 'doi' in df.columns else pd.DataFrame()


def save_all_statistics(results_dir='results'):
    """Main function to generate and save all statistics."""
    results_dir = Path(results_dir)
    results_dir.mkdir(exist_ok=True)
    
    print(f"\n{'='*60}")
    print("COMPREHENSIVE STATISTICAL ANALYSIS")
    print(f"{'='*60}")
    
    # Load data
    df = load_consolidated_data()
    
    # Generate all statistics
    overall_stats = generate_overall_statistics(df)
    year_df, year_source_pivot = analyze_temporal_trends(df)
    journal_df = analyze_journals(df)
    citation_stats, top_cited = analyze_citations(df)
    author_stats, author_dist = analyze_authors(df)
    keyword_df = analyze_keywords(df)
    completeness_df, overall_completeness = analyze_data_quality(df)
    dup_report, doi_dups = identify_potential_duplicates(df)
    
    # Save all results
    print(f"\n{'='*60}")
    print("Saving All Statistical Reports")
    print(f"{'='*60}\n")
    
    overall_stats.to_csv(results_dir / 'overall_statistics.csv')
    print(f"Saved: overall_statistics.csv")
    
    year_df.to_csv(results_dir / 'temporal_analysis.csv', index=False)
    year_source_pivot.to_csv(results_dir / 'temporal_by_source.csv')
    print(f"Saved: temporal_analysis.csv, temporal_by_source.csv")
    
    if not journal_df.empty:
        journal_df.to_csv(results_dir / 'journal_analysis.csv', index=False)
        print(f"Saved: journal_analysis.csv")
    
    if not citation_stats.empty:
        citation_stats.to_csv(results_dir / 'citation_analysis.csv')
        top_cited.to_csv(results_dir / 'top_cited_papers.csv', index=False)
        print(f"Saved: citation_analysis.csv, top_cited_papers.csv")
    
    author_stats.to_csv(results_dir / 'author_statistics.csv', index=False)
    author_dist.to_csv(results_dir / 'author_distribution.csv', index=False)
    print(f"Saved: author_statistics.csv, author_distribution.csv")
    
    if not keyword_df.empty:
        keyword_df.to_csv(results_dir / 'keyword_analysis.csv', index=False)
        print(f"Saved: keyword_analysis.csv")
    
    completeness_df.to_csv(results_dir / 'data_quality_by_source.csv', index=False)
    overall_completeness.to_csv(results_dir / 'field_coverage.csv', index=False)
    print(f"Saved: data_quality_by_source.csv, field_coverage.csv")
    
    dup_report.to_csv(results_dir / 'potential_duplicates_summary.csv')
    if not doi_dups.empty:
        doi_dups.to_csv(results_dir / 'doi_duplicate_records.csv', index=False)
    print(f"Saved: potential_duplicates_summary.csv")
    
    print(f"\n{'='*60}")
    print("All statistical reports generated successfully!")
    print(f"{'='*60}\n")


if __name__ == '__main__':
    save_all_statistics()
