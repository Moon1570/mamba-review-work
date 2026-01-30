"""
Visualization utilities for systematic review.
Generate common plots for systematic reviews: PRISMA flow, publication trends, 
geographic distributions, journal analysis, etc.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from typing import Optional, List, Tuple
from pathlib import Path


# Set default style
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10


def plot_publication_trends(df: pd.DataFrame, 
                           year_column: str = 'year',
                           output_path: Optional[str] = None,
                           figsize: Tuple[int, int] = (10, 6)) -> None:
    """
    Plot publication trends over time.
    
    Args:
        df: DataFrame with paper data
        year_column: Name of the year column
        output_path: Path to save the figure (optional)
        figsize: Figure size (width, height)
    """
    if year_column not in df.columns:
        raise ValueError(f"Column '{year_column}' not found")
    
    # Count papers per year
    year_counts = df[year_column].value_counts().sort_index()
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Bar plot
    ax.bar(year_counts.index, year_counts.values, color='steelblue', alpha=0.7)
    
    # Add trend line
    if len(year_counts) > 1:
        z = np.polyfit(year_counts.index, year_counts.values, 1)
        p = np.poly1d(z)
        ax.plot(year_counts.index, p(year_counts.index), "r--", alpha=0.8, linewidth=2, label='Trend')
    
    ax.set_xlabel('Year', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Publications', fontsize=12, fontweight='bold')
    ax.set_title('Publication Trends Over Time', fontsize=14, fontweight='bold', pad=20)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Figure saved to {output_path}")
    
    plt.show()


def plot_top_journals(df: pd.DataFrame,
                     journal_column: str = 'journal',
                     top_n: int = 10,
                     output_path: Optional[str] = None,
                     figsize: Tuple[int, int] = (10, 8)) -> None:
    """
    Plot top journals/sources.
    
    Args:
        df: DataFrame with paper data
        journal_column: Name of the journal column
        top_n: Number of top journals to show
        output_path: Path to save the figure (optional)
        figsize: Figure size (width, height)
    """
    if journal_column not in df.columns:
        raise ValueError(f"Column '{journal_column}' not found")
    
    journal_counts = df[journal_column].value_counts().head(top_n)
    
    fig, ax = plt.subplots(figsize=figsize)
    
    # Horizontal bar plot
    bars = ax.barh(range(len(journal_counts)), journal_counts.values, color='teal', alpha=0.7)
    ax.set_yticks(range(len(journal_counts)))
    ax.set_yticklabels(journal_counts.index)
    ax.invert_yaxis()
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, journal_counts.values)):
        ax.text(value + 0.1, i, str(value), va='center', fontsize=10)
    
    ax.set_xlabel('Number of Publications', fontsize=12, fontweight='bold')
    ax.set_title(f'Top {top_n} Journals/Sources', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Figure saved to {output_path}")
    
    plt.show()


def plot_keyword_wordcloud(df: pd.DataFrame,
                          keywords_column: str = 'keywords',
                          output_path: Optional[str] = None,
                          figsize: Tuple[int, int] = (12, 8)) -> None:
    """
    Generate word cloud from keywords.
    
    Args:
        df: DataFrame with paper data
        keywords_column: Name of the keywords column
        output_path: Path to save the figure (optional)
        figsize: Figure size (width, height)
    """
    try:
        from wordcloud import WordCloud
    except ImportError:
        print("Warning: wordcloud package not installed. Install with: pip install wordcloud")
        return
    
    if keywords_column not in df.columns:
        raise ValueError(f"Column '{keywords_column}' not found")
    
    # Combine all keywords
    all_keywords = ' '.join(df[keywords_column].dropna().astype(str))
    
    # Generate word cloud
    wordcloud = WordCloud(width=1200, height=800, 
                         background_color='white',
                         colormap='viridis',
                         max_words=100).generate(all_keywords)
    
    fig, ax = plt.subplots(figsize=figsize)
    ax.imshow(wordcloud, interpolation='bilinear')
    ax.axis('off')
    ax.set_title('Keyword Word Cloud', fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Figure saved to {output_path}")
    
    plt.show()


def plot_keyword_frequency(df: pd.DataFrame,
                          keywords_column: str = 'keywords',
                          top_n: int = 15,
                          output_path: Optional[str] = None,
                          figsize: Tuple[int, int] = (10, 8)) -> None:
    """
    Plot top keywords frequency.
    
    Args:
        df: DataFrame with paper data
        keywords_column: Name of the keywords column
        top_n: Number of top keywords to show
        output_path: Path to save the figure (optional)
        figsize: Figure size (width, height)
    """
    from collections import Counter
    import re
    
    if keywords_column not in df.columns:
        raise ValueError(f"Column '{keywords_column}' not found")
    
    # Extract all keywords
    all_keywords = []
    for keywords in df[keywords_column].dropna():
        kw_list = re.split(r'[;,\|]', str(keywords))
        kw_list = [kw.strip().lower() for kw in kw_list if kw.strip()]
        all_keywords.extend(kw_list)
    
    keyword_counts = Counter(all_keywords).most_common(top_n)
    keywords, counts = zip(*keyword_counts) if keyword_counts else ([], [])
    
    fig, ax = plt.subplots(figsize=figsize)
    
    bars = ax.barh(range(len(keywords)), counts, color='coral', alpha=0.7)
    ax.set_yticks(range(len(keywords)))
    ax.set_yticklabels(keywords)
    ax.invert_yaxis()
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, counts)):
        ax.text(value + 0.1, i, str(value), va='center', fontsize=10)
    
    ax.set_xlabel('Frequency', fontsize=12, fontweight='bold')
    ax.set_title(f'Top {top_n} Keywords', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Figure saved to {output_path}")
    
    plt.show()


def plot_cumulative_publications(df: pd.DataFrame,
                                year_column: str = 'year',
                                output_path: Optional[str] = None,
                                figsize: Tuple[int, int] = (10, 6)) -> None:
    """
    Plot cumulative number of publications over time.
    
    Args:
        df: DataFrame with paper data
        year_column: Name of the year column
        output_path: Path to save the figure (optional)
        figsize: Figure size (width, height)
    """
    if year_column not in df.columns:
        raise ValueError(f"Column '{year_column}' not found")
    
    year_counts = df[year_column].value_counts().sort_index()
    cumulative = year_counts.cumsum()
    
    fig, ax = plt.subplots(figsize=figsize)
    
    ax.plot(cumulative.index, cumulative.values, marker='o', linewidth=2, 
            markersize=6, color='darkgreen', alpha=0.7)
    ax.fill_between(cumulative.index, cumulative.values, alpha=0.3, color='green')
    
    ax.set_xlabel('Year', fontsize=12, fontweight='bold')
    ax.set_ylabel('Cumulative Number of Publications', fontsize=12, fontweight='bold')
    ax.set_title('Cumulative Publications Over Time', fontsize=14, fontweight='bold', pad=20)
    ax.grid(alpha=0.3)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Figure saved to {output_path}")
    
    plt.show()


def plot_source_distribution(df: pd.DataFrame,
                            source_column: str = 'source',
                            output_path: Optional[str] = None,
                            figsize: Tuple[int, int] = (10, 6)) -> None:
    """
    Plot distribution of papers by source/database.
    
    Args:
        df: DataFrame with paper data
        source_column: Name of the source column
        output_path: Path to save the figure (optional)
        figsize: Figure size (width, height)
    """
    if source_column not in df.columns:
        raise ValueError(f"Column '{source_column}' not found")
    
    source_counts = df[source_column].value_counts()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=figsize)
    
    # Bar chart
    ax1.bar(range(len(source_counts)), source_counts.values, color='skyblue', alpha=0.7)
    ax1.set_xticks(range(len(source_counts)))
    ax1.set_xticklabels(source_counts.index, rotation=45, ha='right')
    ax1.set_ylabel('Number of Papers', fontsize=11, fontweight='bold')
    ax1.set_title('Papers by Source', fontsize=12, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    
    # Pie chart
    ax2.pie(source_counts.values, labels=source_counts.index, autopct='%1.1f%%',
            startangle=90, colors=sns.color_palette('pastel'))
    ax2.set_title('Source Distribution', fontsize=12, fontweight='bold')
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Figure saved to {output_path}")
    
    plt.show()


def create_prisma_diagram(stages: dict,
                         output_path: Optional[str] = None,
                         figsize: Tuple[int, int] = (10, 12)) -> None:
    """
    Create PRISMA flow diagram.
    
    Args:
        stages: Dictionary with PRISMA stages and counts
                Example: {
                    'identification': 1000,
                    'screening': 800,
                    'eligibility': 200,
                    'included': 50,
                    'removed_duplicates': 200,
                    'excluded_screening': 600,
                    'excluded_eligibility': 150
                }
        output_path: Path to save the figure (optional)
        figsize: Figure size (width, height)
    """
    fig, ax = plt.subplots(figsize=figsize)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 14)
    ax.axis('off')
    
    # Define box style
    box_style = dict(boxstyle='round,pad=0.5', facecolor='lightblue', edgecolor='black', linewidth=2)
    exclude_style = dict(boxstyle='round,pad=0.5', facecolor='lightcoral', edgecolor='black', linewidth=2)
    
    # Identification
    ax.text(5, 13, f"Records identified\n(n = {stages.get('identification', 0)})",
            ha='center', va='center', fontsize=11, bbox=box_style, fontweight='bold')
    
    # Duplicates removed
    if 'removed_duplicates' in stages:
        ax.text(5, 11.5, f"After duplicates removed\n(n = {stages.get('identification', 0) - stages.get('removed_duplicates', 0)})",
                ha='center', va='center', fontsize=11, bbox=box_style, fontweight='bold')
        ax.text(8.5, 11.5, f"Duplicates removed\n(n = {stages.get('removed_duplicates', 0)})",
                ha='center', va='center', fontsize=10, bbox=exclude_style)
    
    # Screening
    ax.text(5, 9.5, f"Records screened\n(n = {stages.get('screening', 0)})",
            ha='center', va='center', fontsize=11, bbox=box_style, fontweight='bold')
    
    if 'excluded_screening' in stages:
        ax.text(8.5, 9.5, f"Excluded\n(n = {stages.get('excluded_screening', 0)})",
                ha='center', va='center', fontsize=10, bbox=exclude_style)
    
    # Eligibility
    ax.text(5, 7.5, f"Full-text assessed\n(n = {stages.get('eligibility', 0)})",
            ha='center', va='center', fontsize=11, bbox=box_style, fontweight='bold')
    
    if 'excluded_eligibility' in stages:
        ax.text(8.5, 7.5, f"Excluded\n(n = {stages.get('excluded_eligibility', 0)})",
                ha='center', va='center', fontsize=10, bbox=exclude_style)
    
    # Included
    ax.text(5, 5.5, f"Studies included\n(n = {stages.get('included', 0)})",
            ha='center', va='center', fontsize=11, bbox=dict(boxstyle='round,pad=0.5', 
                    facecolor='lightgreen', edgecolor='black', linewidth=2), fontweight='bold')
    
    # Add arrows
    arrow_props = dict(arrowstyle='->', lw=2, color='black')
    ax.annotate('', xy=(5, 12.5), xytext=(5, 13.5), arrowprops=arrow_props)
    ax.annotate('', xy=(5, 11), xytext=(5, 12), arrowprops=arrow_props)
    ax.annotate('', xy=(5, 9), xytext=(5, 10), arrowprops=arrow_props)
    ax.annotate('', xy=(5, 7), xytext=(5, 8), arrowprops=arrow_props)
    ax.annotate('', xy=(5, 6), xytext=(5, 7), arrowprops=arrow_props)
    
    ax.set_title('PRISMA Flow Diagram', fontsize=16, fontweight='bold', pad=20)
    
    plt.tight_layout()
    
    if output_path:
        plt.savefig(output_path, bbox_inches='tight')
        print(f"Figure saved to {output_path}")
    
    plt.show()


# Add numpy import at the top
import numpy as np
