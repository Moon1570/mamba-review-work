# Systematic Review Analysis Pipeline

A comprehensive boilerplate for systematic literature reviews with multi-source data consolidation, statistical analysis, visualization generation, and ASReview integration.

## 📁 Repository Structure

```
mamba-review-work/
├── data/
│   ├── raw/              # Original exported data (CSV, BibTeX, RIS, Excel)
│   └── processed/        # Consolidated data ready for analysis
├── scripts/
│   ├── data_loader.py              # Load papers from various formats
│   ├── data_cleaning.py            # Deduplication and cleaning utilities
│   ├── eda_utils.py                # Exploratory data analysis functions
│   ├── visualization.py            # Figure generation (PRISMA, trends, etc.)
│   ├── consolidate_excel.py        # Multi-source data consolidation ⭐
│   ├── generate_statistics.py      # Comprehensive statistical analysis ⭐
│   ├── create_visualizations.py    # Generate all figures ⭐
│   ├── generate_excel_report.py    # Create Excel/Markdown reports ⭐
│   └── run_full_analysis.py        # Master pipeline script ⭐
├── notebooks/
│   └── paper_analysis.ipynb        # Interactive analysis notebook
├── figures/              # Generated plots and diagrams (13+ visualizations)
├── results/              # Analysis outputs (10+ CSV reports, Excel workbook)
└── docs/                 # Documentation (protocols, analysis plan)
```

⭐ = New analysis pipeline scripts

## 🚀 Quick Start

### Option A: Full Automated Pipeline (Recommended)

```bash
# 1. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Place your Excel file in repository root
# (Expected: all conf papers.xls)

# 4. Run complete analysis pipeline
python scripts/run_full_analysis.py
```

This generates:
- ✅ Consolidated datasets (2,677+ papers)
- ✅ Statistical reports (10+ CSV files)
- ✅ Visualizations (13+ figures)
- ✅ Excel workbook with all metrics
- ✅ Executive summary (Markdown)
- ✅ ASReview-ready import file

### Option B: Interactive Jupyter Analysis

```bash
# 1. Setup environment (same as above)
source .venv/bin/activate

# 2. Add data to data/raw/ directory
# Supported: CSV, Excel, BibTeX, RIS

# 3. Launch Jupyter notebook
jupyter notebook notebooks/paper_analysis.ipynb
```

### Option C: Run Individual Phases

```bash
# Phase 1: Data consolidation only
python scripts/run_full_analysis.py --phase consolidate

# Phase 2: Statistics only
python scripts/run_full_analysis.py --phase statistics

# Phase 3: Visualizations only
python scripts/run_full_analysis.py --phase visualize

# Phase 4: Excel/Markdown reports only
python scripts/run_full_analysis.py --phase report
```

## 📊 Features

### 🔄 Multi-Source Data Consolidation
- Handles 9+ different data sources with varying schemas
- Automatic column mapping and standardization
- Supports: PubMed, IEEE, ACM, Taylor & Francis, Google Scholar, CVPR, MICCAI, NeurIPS, arXiv
- Preserves source information for traceability
- Exports ASReview-compatible format

### 📈 Comprehensive Statistical Analysis
- **Overall Statistics**: Total papers, date range, field completeness
- **Temporal Analysis**: Publication trends by year and source
- **Journal Analysis**: Top 50 venues, publication patterns
- **Citation Analysis**: Metrics from Google Scholar, IEEE, Taylor & Francis
- **Author Analysis**: Collaboration patterns, prolific authors
- **Keyword Analysis**: Top 50 topics and frequency trends
- **Data Quality**: Field completeness matrix by source
- **Duplicate Detection**: Flags potential duplicates (info only, no removal)

### 📊 Rich Visualizations (13+ Figures)
- Publisher/source distribution (bar + pie charts)
- Publication trends over time (line + stacked area + histogram)
- Top 30 journals (horizontal bar chart)
- Citation distribution and top cited papers
- Data completeness heatmap
- Author collaboration patterns
- Keyword frequency bar chart
- Keyword word cloud (optional)

### 🔗 ASReview Integration
- Exports `asreview_ready.csv` with required columns
- Preserves all records (no automatic deduplication)
- Compatible with ASReview screening workflow
- Provides duplicate flagging for informed decisions

### 📋 Comprehensive Reporting
- Multi-sheet Excel workbook with all statistics
- Executive summary in Markdown format
- 10+ detailed CSV reports
- Publication-ready visualizations

## 📤 Generated Outputs

### Data Files (`data/processed/`)
- `consolidated_papers_all.csv` - All 2,677+ papers from all sources
- `asreview_ready.csv` - ASReview import format
- Individual source files (medpub, IEEE, ACM, etc.)

### Statistical Reports (`results/`)
- `source_distribution.csv` - Papers per source
- `temporal_analysis.csv` - Publication trends
- `top_journals.csv` - Top 50 journals
- `citation_statistics.csv` - Citation metrics
- `top_cited_papers.csv` - Top 50 most-cited
- `author_statistics.csv` - Collaboration patterns
- `top_keywords.csv` - Top 50 keywords
- `data_quality_summary.csv` - Field completeness
- `potential_duplicates.csv` - Flagged duplicates
- `systematic_review_statistics.xlsx` - Complete Excel workbook
- `executive_summary.md` - Markdown summary

### Visualizations (`figures/`)
- `01_source_distribution_bar.png` - Papers per source
- `02_source_distribution_pie.png` - Source proportions
- `03_publications_over_time.png` - Temporal trends
- `04_publications_by_source_stacked.png` - Stacked area by source
- `05_publication_year_histogram.png` - Year distribution
- `06_top_journals.png` - Top 30 journals
- `07_citation_distribution.png` - Citation histogram
- `08_top_cited_papers.png` - Top 20 cited papers
- `09_data_completeness_heatmap.png` - Field availability
- `10_authors_per_paper.png` - Collaboration distribution
- `11_top_keywords.png` - Top 50 keywords
- `12_keyword_wordcloud.png` - Keyword cloud (optional)

## 📖 Usage Examples

### Run Complete Pipeline

```bash
source .venv/bin/activate
python scripts/run_full_analysis.py
```

### Inspect Excel Structure

```python
python scripts/inspect_excel.py
```

### Manual Analysis (Python)

```python
import pandas as pd

# Load consolidated data
df = pd.read_csv('data/processed/consolidated_papers_all.csv')

# Filter by source
ieee_papers = df[df['source'] == 'IEEE']

# Analyze temporal trends
yearly_counts = df.groupby('year').size()

# Get papers with citations
cited = df[df['cited_by'].notna()]
```

### Interactive Analysis (Jupyter)

```python
from scripts.data_loader import PaperDataLoader
from scripts.eda_utils import *
from scripts.visualization import *

# Load and explore
loader = PaperDataLoader('data/processed/consolidated_papers_all.csv')
df = loader.load_csv()

# Generate custom visualizations
plot_publication_trends(df, output_path='figures/custom_trends.png')
plot_keyword_wordcloud(df, output_path='figures/custom_wordcloud.png')
```

## 🔄 Recommended Workflow: Integration with ASReview

### Pre-ASReview (This Pipeline)
1. **Consolidate** papers from multiple sources
2. **Generate** comprehensive statistics on full dataset (2,677 papers)
3. **Identify** data quality issues and potential duplicates
4. **Export** ASReview-ready format

### ASReview Screening
5. **Import** `data/processed/asreview_ready.csv` to ASReview
6. **Handle** deduplication using ASReview's tools
7. **Screen** papers with AI-assisted active learning
8. **Select** papers for full-text review

### Post-ASReview Analysis
9. **Analyze** selected papers using this pipeline
10. **Generate** visualizations of included/excluded papers
11. **Track** screening decisions and create PRISMA diagram

## 🔧 Customization

### Modify Column Mappings

Edit `scripts/consolidate_excel.py` for your data sources:

```python
column_mappings = {
    'your_source': {
        'title': 'Your Title Column',
        'authors': 'Your Authors Column',
        'journal': 'Your Journal Column',
        # ... add more mappings
    }
}
```

### Add Custom Analyses

Add to `scripts/generate_statistics.py`:

```python
def analyze_your_metric(df):
    # Your analysis code
    return results_df
```

### Customize Visualizations

Modify `scripts/create_visualizations.py`:

```python
# Change color schemes
sns.set_palette("your_palette")

# Adjust figure sizes
plt.figure(figsize=(width, height))
```

## 📦 Dependencies

Required packages (Python 3.8+):
- pandas >= 2.0.0
- numpy >= 1.24.0
- matplotlib >= 3.7.0
- seaborn >= 0.12.0
- openpyxl >= 3.1.0
- xlrd >= 2.0.1 (for .xls support)
- wordcloud >= 1.9.0 (optional)
- jupyter >= 1.0.0

Install all dependencies:
```bash
pip install -r requirements.txt
```

## 🐛 Troubleshooting

### Common Issues

**ModuleNotFoundError: xlrd**
```bash
pip install xlrd
```

**Cannot read .xls file**
- Ensure xlrd >= 2.0.1 is installed
- Verify file is .xls format (not renamed .xlsx)

**Missing visualizations**
- Check `data_quality_summary.csv` for field completeness
- Some sources may lack certain fields (e.g., citations)

**Python version issues**
- Requires Python 3.8+
- Tested on Python 3.13

## 📚 Documentation

- **Analysis Plan**: `docs/analysis_plan.md` - Detailed methodology
- **Protocol Template**: `docs/protocol.md` - Systematic review protocol
- **Jupyter Notebook**: `notebooks/paper_analysis.ipynb` - Interactive analysis

## 🤝 Contributing

This is a boilerplate template for systematic reviews. Customize for your needs:
- Update column mappings for your data sources
- Add domain-specific analyses
- Customize visualizations
- Extend reporting formats

## 📄 Resources

- [PRISMA Guidelines](http://www.prisma-statement.org/)
- [ASReview Documentation](https://asreview.readthedocs.io/)
- [Systematic Review Process](https://guides.library.harvard.edu/systematic_reviews)

## ✅ Next Steps After Running Pipeline

1. Review `results/executive_summary.md`
2. Open `results/systematic_review_statistics.xlsx`
3. Examine visualizations in `figures/`
4. Check `results/potential_duplicates.csv`
5. Import `data/processed/asreview_ready.csv` to ASReview
6. Begin AI-assisted screening in ASReview

---

**Happy Reviewing! 📖✨**
