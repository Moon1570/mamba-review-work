"""
Create all visualizations for systematic review analysis.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from pathlib import Path

# Set style
sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300
plt.rcParams['savefig.dpi'] = 300
plt.rcParams['font.size'] = 10


def create_output_dir(output_dir='figures'):
    """Create output directory for figures."""
    Path(output_dir).mkdir(exist_ok=True)
    return Path(output_dir)


def plot_publisher_distribution(df, output_dir):
    """Plot publisher/source distribution."""
    print("Creating publisher distribution charts...")
    
    source_counts = df['source'].value_counts()
    
    # Bar chart
    fig, ax = plt.subplots(figsize=(12, 6))
    bars = ax.bar(range(len(source_counts)), source_counts.values, color='steelblue', alpha=0.7)
    ax.set_xticks(range(len(source_counts)))
    ax.set_xticklabels(source_counts.index, rotation=45, ha='right')
    ax.set_xlabel('Source', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Papers', fontsize=12, fontweight='bold')
    ax.set_title('Papers per Source', fontsize=14, fontweight='bold', pad=20)
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, source_counts.values)):
        ax.text(i, value + 10, str(value), ha='center', va='bottom', fontsize=9)
    
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'publisher_distribution_bar.png', bbox_inches='tight')
    plt.close()
    
    # Pie chart
    fig, ax = plt.subplots(figsize=(10, 8))
    colors = sns.color_palette('Set3', len(source_counts))
    wedges, texts, autotexts = ax.pie(source_counts.values, labels=source_counts.index, 
                                        autopct='%1.1f%%', startangle=90, colors=colors)
    ax.set_title('Source Distribution', fontsize=14, fontweight='bold', pad=20)
    plt.setp(autotexts, size=9, weight='bold')
    plt.tight_layout()
    plt.savefig(output_dir / 'publisher_distribution_pie.png', bbox_inches='tight')
    plt.close()
    
    print("  Saved: publisher_distribution_bar.png, publisher_distribution_pie.png")


def plot_temporal_trends(df, output_dir):
    """Plot publication trends over time."""
    print("Creating temporal trend charts...")
    
    # Overall trends
    year_counts = df['year'].value_counts().sort_index()
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(year_counts.index, year_counts.values, color='teal', alpha=0.7)
    
    # Trend line
    if len(year_counts) > 2:
        z = np.polyfit(year_counts.index, year_counts.values, 1)
        p = np.poly1d(z)
        ax.plot(year_counts.index, p(year_counts.index), "r--", alpha=0.8, linewidth=2, label='Trend')
    
    ax.set_xlabel('Year', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Publications', fontsize=12, fontweight='bold')
    ax.set_title('Publication Trends Over Time', fontsize=14, fontweight='bold', pad=20)
    ax.legend()
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'publication_trends_overall.png', bbox_inches='tight')
    plt.close()
    
    # Stacked area by source
    year_source = df.groupby(['year', 'source']).size().unstack(fill_value=0)
    
    fig, ax = plt.subplots(figsize=(14, 7))
    year_source.plot(kind='area', stacked=True, ax=ax, alpha=0.7, colormap='tab20')
    ax.set_xlabel('Year', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Publications', fontsize=12, fontweight='bold')
    ax.set_title('Publication Trends by Source', fontsize=14, fontweight='bold', pad=20)
    ax.legend(title='Source', bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=8)
    ax.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'publication_trends_by_source.png', bbox_inches='tight')
    plt.close()
    
    # Year histogram
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.hist(df['year'].dropna(), bins=20, color='darkgreen', alpha=0.7, edgecolor='black')
    ax.set_xlabel('Year', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Papers', fontsize=12, fontweight='bold')
    ax.set_title('Distribution of Papers by Year', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'year_distribution_histogram.png', bbox_inches='tight')
    plt.close()
    
    print("  Saved: publication_trends_overall.png, publication_trends_by_source.png, year_distribution_histogram.png")


def plot_top_journals(df, output_dir, top_n=30):
    """Plot top journals."""
    print(f"Creating top {top_n} journals chart...")
    
    if 'journal' not in df.columns or df['journal'].isna().all():
        print("  Skipped: No journal data available")
        return
    
    journal_counts = df['journal'].value_counts().head(top_n)
    
    fig, ax = plt.subplots(figsize=(12, 10))
    bars = ax.barh(range(len(journal_counts)), journal_counts.values, color='coral', alpha=0.7)
    ax.set_yticks(range(len(journal_counts)))
    ax.set_yticklabels(journal_counts.index, fontsize=9)
    ax.invert_yaxis()
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, journal_counts.values)):
        ax.text(value + 0.5, i, str(value), va='center', fontsize=8)
    
    ax.set_xlabel('Number of Papers', fontsize=12, fontweight='bold')
    ax.set_title(f'Top {top_n} Journals/Venues', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'top_journals_bar.png', bbox_inches='tight')
    plt.close()
    
    print("  Saved: top_journals_bar.png")


def plot_citation_analysis(df, output_dir):
    """Plot citation-related charts."""
    print("Creating citation analysis charts...")
    
    if 'citations' not in df.columns or df['citations'].isna().all():
        print("  Skipped: No citation data available")
        return
    
    cite_df = df[df['citations'].notna()].copy()
    
    # Citation distribution histogram
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.hist(cite_df['citations'], bins=50, color='purple', alpha=0.7, edgecolor='black')
    ax.set_xlabel('Number of Citations', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Papers', fontsize=12, fontweight='bold')
    ax.set_title('Citation Distribution', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'citation_distribution.png', bbox_inches='tight')
    plt.close()
    
    # Top cited papers
    top_cited = cite_df.nlargest(20, 'citations')
    
    fig, ax = plt.subplots(figsize=(14, 10))
    bars = ax.barh(range(len(top_cited)), top_cited['citations'].values, color='darkred', alpha=0.7)
    ax.set_yticks(range(len(top_cited)))
    # Truncate long titles
    labels = [title[:80] + '...' if len(str(title)) > 80 else title 
              for title in top_cited['title'].values]
    ax.set_yticklabels(labels, fontsize=8)
    ax.invert_yaxis()
    
    # Add value labels
    for i, (bar, value) in enumerate(zip(bars, top_cited['citations'].values)):
        ax.text(value + 5, i, str(int(value)), va='center', fontsize=8)
    
    ax.set_xlabel('Number of Citations', fontsize=12, fontweight='bold')
    ax.set_title('Top 20 Most Cited Papers', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'top_cited_papers.png', bbox_inches='tight')
    plt.close()
    
    print("  Saved: citation_distribution.png, top_cited_papers.png")


def plot_data_completeness(df, output_dir):
    """Plot data completeness heatmap."""
    print("Creating data completeness heatmap...")
    
    fields = ['title', 'authors', 'year', 'doi', 'journal', 'abstract', 'keywords', 'citations']
    available_fields = [f for f in fields if f in df.columns]
    
    # Calculate completeness percentages
    completeness = []
    sources = df['source'].unique()
    
    for source in sources:
        source_df = df[df['source'] == source]
        row = [source]
        for field in available_fields:
            pct = (source_df[field].notna().sum() / len(source_df) * 100)
            row.append(pct)
        completeness.append(row)
    
    completeness_df = pd.DataFrame(completeness, columns=['Source'] + available_fields)
    completeness_df = completeness_df.set_index('Source')
    
    # Create heatmap
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(completeness_df, annot=True, fmt='.1f', cmap='YlGnBu', 
                cbar_kws={'label': 'Completeness %'}, ax=ax)
    ax.set_title('Data Completeness by Source and Field', fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Field', fontsize=12, fontweight='bold')
    ax.set_ylabel('Source', fontsize=12, fontweight='bold')
    plt.tight_layout()
    plt.savefig(output_dir / 'data_completeness_heatmap.png', bbox_inches='tight')
    plt.close()
    
    print("  Saved: data_completeness_heatmap.png")


def plot_author_collaboration(df, output_dir):
    """Plot author collaboration patterns."""
    print("Creating author collaboration chart...")
    
    # Count authors per paper
    import re
    def count_authors(authors_str):
        if pd.isna(authors_str):
            return 0
        authors = re.split(r'[;,]|and', str(authors_str))
        return len([a for a in authors if a.strip()])
    
    df['author_count'] = df['authors'].apply(count_authors)
    
    # Distribution
    author_dist = df['author_count'].value_counts().sort_index()
    
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.bar(author_dist.index, author_dist.values, color='orange', alpha=0.7)
    ax.set_xlabel('Number of Authors', fontsize=12, fontweight='bold')
    ax.set_ylabel('Number of Papers', fontsize=12, fontweight='bold')
    ax.set_title('Author Collaboration Patterns', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'authors_per_paper.png', bbox_inches='tight')
    plt.close()
    
    print("  Saved: authors_per_paper.png")


def plot_keyword_analysis(df, output_dir, top_n=50):
    """Plot keyword frequency."""
    print(f"Creating keyword analysis charts (top {top_n})...")
    
    if 'keywords' not in df.columns or df['keywords'].isna().all():
        print("  Skipped: No keyword data available")
        return
    
    # Extract keywords
    import re
    from collections import Counter
    
    all_keywords = []
    for keywords in df['keywords'].dropna():
        kw_list = re.split(r'[;,\|]', str(keywords))
        kw_list = [kw.strip().lower() for kw in kw_list if kw.strip()]
        all_keywords.extend(kw_list)
    
    keyword_counts = Counter(all_keywords).most_common(top_n)
    keywords, counts = zip(*keyword_counts) if keyword_counts else ([], [])
    
    # Bar chart
    fig, ax = plt.subplots(figsize=(12, 14))
    bars = ax.barh(range(len(keywords)), counts, color='mediumseagreen', alpha=0.7)
    ax.set_yticks(range(len(keywords)))
    ax.set_yticklabels(keywords, fontsize=8)
    ax.invert_yaxis()
    
    for i, (bar, value) in enumerate(zip(bars, counts)):
        ax.text(value + 0.5, i, str(value), va='center', fontsize=7)
    
    ax.set_xlabel('Frequency', fontsize=12, fontweight='bold')
    ax.set_title(f'Top {top_n} Keywords', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_dir / 'keyword_frequency.png', bbox_inches='tight')
    plt.close()
    
    # Word cloud if available
    try:
        from wordcloud import WordCloud
        
        text = ' '.join(all_keywords)
        wordcloud = WordCloud(width=1200, height=800, background_color='white',
                             colormap='viridis', max_words=100).generate(text)
        
        fig, ax = plt.subplots(figsize=(14, 8))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        ax.set_title('Keyword Word Cloud', fontsize=16, fontweight='bold', pad=20)
        plt.tight_layout()
        plt.savefig(output_dir / 'keyword_wordcloud.png', bbox_inches='tight')
        plt.close()
        
        print("  Saved: keyword_frequency.png, keyword_wordcloud.png")
    except ImportError:
        print("  Saved: keyword_frequency.png (wordcloud package not available)")


def create_all_visualizations():
    """Main function to create all visualizations."""
    print(f"\n{'='*60}")
    print("CREATING ALL VISUALIZATIONS")
    print(f"{'='*60}\n")
    
    # Load data
    df = pd.read_csv('data/processed/consolidated_papers_all.csv')
    
    # Create output directory
    output_dir = create_output_dir()
    
    # Generate all plots
    plot_publisher_distribution(df, output_dir)
    plot_temporal_trends(df, output_dir)
    plot_top_journals(df, output_dir)
    plot_citation_analysis(df, output_dir)
    plot_data_completeness(df, output_dir)
    plot_author_collaboration(df, output_dir)
    plot_keyword_analysis(df, output_dir)
    
    print(f"\n{'='*60}")
    print("All visualizations created successfully!")
    print(f"Saved to: {output_dir}/")
    print(f"{'='*60}\n")


if __name__ == '__main__':
    create_all_visualizations()
