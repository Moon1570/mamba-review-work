"""
Exploratory Data Analysis utilities for systematic review.
Functions for analyzing paper datasets.
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Optional
from collections import Counter
import re


def get_publication_trends(df: pd.DataFrame, year_column: str = 'year') -> pd.DataFrame:
    """
    Analyze publication trends over time.
    
    Args:
        df: DataFrame with paper data
        year_column: Name of the year column
        
    Returns:
        DataFrame with year counts
    """
    if year_column not in df.columns:
        raise ValueError(f"Column '{year_column}' not found")
    
    trends = df[year_column].value_counts().sort_index()
    trends_df = pd.DataFrame({
        'year': trends.index,
        'count': trends.values,
        'cumulative': trends.values.cumsum()
    })
    
    return trends_df


def get_top_journals(df: pd.DataFrame, journal_column: str = 'journal', 
                     top_n: int = 10) -> pd.DataFrame:
    """
    Get most frequent journals/sources.
    
    Args:
        df: DataFrame with paper data
        journal_column: Name of the journal column
        top_n: Number of top journals to return
        
    Returns:
        DataFrame with journal counts
    """
    if journal_column not in df.columns:
        raise ValueError(f"Column '{journal_column}' not found")
    
    journal_counts = df[journal_column].value_counts().head(top_n)
    
    result = pd.DataFrame({
        'journal': journal_counts.index,
        'count': journal_counts.values,
        'percentage': (journal_counts.values / len(df) * 100).round(2)
    })
    
    return result


def extract_keywords_frequency(df: pd.DataFrame, keywords_column: str = 'keywords',
                               top_n: int = 20) -> pd.DataFrame:
    """
    Extract and count keyword frequencies.
    
    Args:
        df: DataFrame with paper data
        keywords_column: Name of the keywords column
        top_n: Number of top keywords to return
        
    Returns:
        DataFrame with keyword frequencies
    """
    if keywords_column not in df.columns:
        print(f"Warning: Column '{keywords_column}' not found")
        return pd.DataFrame(columns=['keyword', 'count'])
    
    all_keywords = []
    
    for keywords in df[keywords_column].dropna():
        # Split by common delimiters
        kw_list = re.split(r'[;,\|]', str(keywords))
        kw_list = [kw.strip().lower() for kw in kw_list if kw.strip()]
        all_keywords.extend(kw_list)
    
    keyword_counts = Counter(all_keywords).most_common(top_n)
    
    result = pd.DataFrame(keyword_counts, columns=['keyword', 'count'])
    result['percentage'] = (result['count'] / len(df) * 100).round(2)
    
    return result


def extract_author_info(df: pd.DataFrame, authors_column: str = 'authors',
                       top_n: int = 20) -> Dict[str, pd.DataFrame]:
    """
    Extract author statistics.
    
    Args:
        df: DataFrame with paper data
        authors_column: Name of the authors column
        top_n: Number of top authors to return
        
    Returns:
        Dictionary with 'top_authors' and 'collaboration_stats' DataFrames
    """
    if authors_column not in df.columns:
        print(f"Warning: Column '{authors_column}' not found")
        return {
            'top_authors': pd.DataFrame(columns=['author', 'count']),
            'collaboration_stats': pd.DataFrame()
        }
    
    all_authors = []
    author_counts_per_paper = []
    
    for authors in df[authors_column].dropna():
        # Split by common delimiters
        author_list = re.split(r'[;,]|and', str(authors))
        author_list = [a.strip() for a in author_list if a.strip() and len(a.strip()) > 1]
        
        all_authors.extend(author_list)
        author_counts_per_paper.append(len(author_list))
    
    # Top authors
    author_counts = Counter(all_authors).most_common(top_n)
    top_authors_df = pd.DataFrame(author_counts, columns=['author', 'count'])
    
    # Collaboration statistics
    collab_stats = pd.DataFrame({
        'metric': [
            'Mean authors per paper',
            'Median authors per paper',
            'Single-author papers',
            'Multi-author papers'
        ],
        'value': [
            np.mean(author_counts_per_paper) if author_counts_per_paper else 0,
            np.median(author_counts_per_paper) if author_counts_per_paper else 0,
            sum(1 for c in author_counts_per_paper if c == 1),
            sum(1 for c in author_counts_per_paper if c > 1)
        ]
    })
    
    return {
        'top_authors': top_authors_df,
        'collaboration_stats': collab_stats
    }


def analyze_missing_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Analyze missing data patterns.
    
    Args:
        df: DataFrame with paper data
        
    Returns:
        DataFrame with missing data statistics
    """
    missing_stats = pd.DataFrame({
        'column': df.columns,
        'missing_count': df.isnull().sum().values,
        'missing_percentage': (df.isnull().sum() / len(df) * 100).round(2).values
    })
    
    missing_stats = missing_stats.sort_values('missing_count', ascending=False)
    
    return missing_stats


def get_dataset_overview(df: pd.DataFrame) -> Dict:
    """
    Get comprehensive overview of the dataset.
    
    Args:
        df: DataFrame with paper data
        
    Returns:
        Dictionary with various statistics
    """
    overview = {
        'total_papers': len(df),
        'columns': list(df.columns),
        'date_range': None,
        'sources': None,
        'completeness': (df.notna().sum() / len(df) * 100).round(2).to_dict()
    }
    
    if 'year' in df.columns and df['year'].notna().any():
        overview['date_range'] = (
            int(df['year'].min()),
            int(df['year'].max())
        )
        overview['papers_per_year'] = df['year'].value_counts().to_dict()
    
    if 'source' in df.columns:
        overview['sources'] = df['source'].value_counts().to_dict()
    
    return overview


def search_papers(df: pd.DataFrame, query: str, 
                 search_columns: List[str] = None) -> pd.DataFrame:
    """
    Search papers by keyword in specified columns.
    
    Args:
        df: DataFrame with paper data
        query: Search query (case-insensitive)
        search_columns: Columns to search in (default: ['title', 'abstract', 'keywords'])
        
    Returns:
        Filtered DataFrame with matching papers
    """
    if search_columns is None:
        search_columns = ['title', 'abstract', 'keywords']
    
    # Filter to existing columns
    search_columns = [col for col in search_columns if col in df.columns]
    
    if not search_columns:
        print("Warning: None of the specified search columns exist")
        return df.iloc[0:0]  # Return empty DataFrame
    
    # Create mask for matching papers
    mask = pd.Series([False] * len(df))
    
    for col in search_columns:
        mask |= df[col].astype(str).str.contains(query, case=False, na=False)
    
    return df[mask]
