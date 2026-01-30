# Systematic Review Analysis Plan
## Excel Multi-Tab Analysis for Publisher Data

**Created:** November 19, 2025  
**Updated:** November 20, 2025  
**File:** `all conf papers.xls`  
**Total Papers:** ~2,677 across 9 sources

### 📊 Actual Data Structure (Inspected)

| Sheet Name | Rows | Columns | Key Columns Available |
|------------|------|---------|----------------------|
| medpub | 271 | 11 | PMID, Title, Authors, Journal/Book, Publication Year, DOI |
| Taylor and Francis | 107 | 12 | Article title, Authors, Journal title, Volume year, DOI |
| ACM Digital Lib | 722 | 82 | Title, Author, Publication Year, DOI, Abstract Note |
| IEEE | 1,302 | 29 | Document Title, Authors, Publication Year, DOI, Abstract |
| Google Scholar | 200 | 26 | Title, Authors, Year, DOI, Abstract, Cites |
| CVPR | 16 | 87 | Title, Author, Publication Year, DOI, Abstract Note |
| MICCAI | 12 | 87 | Title, Author, Publication Year, DOI, Abstract Note |
| NeuralPS | 18 | 87 | Title, Author, Publication Year, DOI, Abstract Note |
| Arxiv | 29 | 87 | Title, Author, Publication Year, DOI, Abstract Note |

**Key Observations:**
- IEEE has the most papers (1,302 - 49% of total)
- ACM Digital Library is second (722 papers)
- Conference proceedings (CVPR, MICCAI, NeuralPS) have fewer papers
- Column structures vary significantly between sources
- All sources have: Title, Authors, Year, DOI (mostly)

---

## 📋 Objectives

Extract comprehensive statistical reports and metrics from a multi-tab Excel file containing papers from different publishers/databases for systematic review analysis.

---

## 🎯 Phase 1: Data Exploration & Understanding ✅ COMPLETED

### Tasks:
1. **Load Excel file and examine structure** ✅
   - [x] List all sheet/tab names (9 sheets identified)
   - [x] Identify columns in each sheet
   - [x] Document row counts per sheet
   - [ ] Check data types and formats
   - [ ] Assess data quality (missing values, duplicates)

2. **Document sheet-level information** ✅
   - [x] Number of papers per publisher/tab
   - [ ] Column mappings between different publishers (next step)
   - [x] Identify common vs. unique columns (basic overview done)

### Completed Output:
- ✅ Summary table of all sheets with row counts in `results/inspect_summary.txt`
- ✅ Column inventory for each sheet (sample rows captured)
- ⏳ Data quality report (pending)

---

## 🎯 Phase 2: Data Consolidation (No Deduplication)

**Note:** Deduplication will be handled separately using ASReview. This phase focuses on data standardization and consolidation only.

### Standardized Column Mapping (To Implement):

```python
column_mapping = {
    'medpub': {
        'Title': 'title',
        'Authors': 'authors',
        'Publication Year': 'year',
        'Journal/Book': 'journal',
        'DOI': 'doi',
        'PMID': 'pmid',
        'Citation': 'citation'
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
        'Abstract Note': 'abstract'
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
    # CVPR, MICCAI, NeuralPS, Arxiv use similar structure
    'conference_format': {
        'Title': 'title',
        'Author': 'authors',
        'Publication Year': 'year',
        'Publication Title': 'journal',
        'DOI': 'doi',
        'Abstract Note': 'abstract'
    }
}
```

### Tasks:
1. **Standardize column names across all sheets**
   - [ ] Apply column mapping to each sheet
   - [ ] Handle missing or extra columns
   - [ ] Create 'source' column to track origin
   - [ ] Add 'record_id' for tracking
   
2. **Merge data from all tabs**
   - [ ] Combine all sheets into single DataFrame (keep ALL rows)
   - [ ] Preserve source information
   - [ ] Track row counts from each source
   - [ ] Maintain original row order within each source
   
3. **Basic data cleaning** (NO deduplication)
   - [ ] Clean year/date fields (extract 4-digit year)
   - [ ] Standardize author formats (preserve all variations)
   - [ ] Handle missing values (mark as NaN)
   - [ ] Clean DOI formatting (remove prefixes if any)
   - [ ] Preserve all records including potential duplicates

### Expected Output:
- Single consolidated DataFrame with ALL 2,677 rows
- Source distribution report
- Data quality metrics per source
- Cleaned dataset saved as `data/processed/consolidated_papers_all.csv`
- Ready for ASReview import

---

## 🎯 Phase 3: Statistical Analysis

### 3.1 Overall Statistics
- **Total papers**: Before and after deduplication
- **Date range**: Earliest to latest publication year
- **Unique journals/sources**: Count and list
- **Completeness metrics**: Percentage of papers with DOI, abstract, keywords, etc.

### 3.2 Publisher/Database Analysis
- **Papers per publisher**: Count and percentage
  - IEEE: 1,302 papers (48.6%)
  - ACM Digital Lib: 722 papers (27.0%)
  - medpub: 271 papers (10.1%)
  - Google Scholar: 200 papers (7.5%)
  - Taylor and Francis: 107 papers (4.0%)
  - Arxiv: 29 papers (1.1%)
  - NeuralPS: 18 papers (0.7%)
  - CVPR: 16 papers (0.6%)
  - MICCAI: 12 papers (0.4%)
- **Potential overlap statistics** (informational only, no removal):
  - Count papers with same DOI across sources (if DOI available)
  - List papers appearing in multiple sources
  - Calculate potential overlap percentage
  - Note: Actual deduplication will be done in ASReview
- **Coverage comparison**: 
  - Which publisher has most complete metadata (DOI, abstract, citations)?
  - Data completeness score per source
  - Field availability matrix (Title, Authors, Year, DOI, Abstract, Keywords, Citations)

### 3.3 Publication Trends
- **Publications per year**: Overall and by publisher
- **Growth rate**: Year-over-year changes
- **Publication velocity**: Cumulative trends
- **Recent vs. historical**: Distribution analysis

### 3.4 Journal Analysis
- **Top 20 journals**: Ranked by publication count
- **Journal distribution**: Number of papers per journal
- **Publisher-journal mapping**: Which publisher indexes which journals best
- **Journal impact**: If impact factor data available

### 3.5 Content Analysis
- **Keyword frequency**: Top 50 keywords
- **Keyword co-occurrence**: Network analysis
- **Topic clustering**: If abstracts available
- **Research trends**: Emerging vs. declining topics

### 3.6 Author Analysis
- **Most prolific authors**: Top 20
- **Author collaboration patterns**: Single vs. multi-author papers
- **Average authors per paper**: Overall and by year
- **Geographic distribution**: If affiliation data available

### 3.7 Data Quality Metrics
- **Missing data by field**: Percentage and count for each source
  - Title completeness (should be 100%)
  - Authors completeness
  - Year completeness
  - DOI availability
  - Abstract availability
  - Keywords availability
  - Citations availability
- **Data completeness by publisher**: Comparison table with scores
- **Potential duplicate indicators** (for information only):
  - Papers with identical DOIs
  - Papers with very similar titles
  - Overlap matrix between sources
  - Note: These are flagged but NOT removed

### 3.8 Citation Analysis (where available)
- **Citation metrics** from sources that provide them:
  - Google Scholar: Citation counts
  - IEEE: Article Citation Count
  - Taylor & Francis: Crossref citations
- **Citation distribution**:
  - Mean, median, max citations per paper
  - Citation trends over years
  - Top 20 most cited papers
  - Papers with zero citations
- **Citation coverage**: Which sources provide citation data

### 3.9 Field-Specific Analysis
- **Conference vs Journal papers**: Distribution
- **Document types**: Journal articles, conference papers, preprints
- **Geographic distribution**: If author affiliations available
- **Institution analysis**: Top contributing institutions (if data available)
- **Funding information**: If available in any source

---

## 🎯 Phase 4: Visualization

### Generate the following figures:

1. **PRISMA Flow Diagram**
   - Records identified (total from all publishers)
   - Duplicates removed
   - Records screened
   - Final included

2. **Publisher Analysis**
   - Bar chart: Papers per publisher
   - Pie chart: Publisher distribution
   - Heatmap: Data completeness by publisher (all fields)
   - Table: Field availability matrix
   - Bar chart: Citation coverage by source

3. **Temporal Analysis**
   - Line plot: Publications over time (overall)
   - Stacked area: Publications by publisher over time
   - Bar chart: Year-over-year growth rates
   - Cumulative curve: Growth trajectory

4. **Journal Analysis**
   - Horizontal bar: Top 20 journals
   - Treemap: Journal distribution
   - Publisher-journal matrix: Heatmap

5. **Content Analysis**
   - Word cloud: Keywords
   - Bar chart: Top 50 keywords
   - Network graph: Keyword co-occurrence
   - Bubble chart: Topic clusters (if applicable)

6. **Author Analysis**
   - Bar chart: Top 20 authors
   - Histogram: Authors per paper distribution
   - Collaboration network: If feasible

---

## 🎯 Phase 5: Report Generation

### Statistical Summary Report
Create comprehensive report including:

1. **Executive Summary**
   - Total papers (before/after deduplication)
   - Date range
   - Key findings

2. **Data Collection Summary**
   - Publishers/databases searched
   - Papers retrieved per source
   - Overlap statistics

3. **Descriptive Statistics**
   - All metrics from Phase 3
   - Tables and charts

4. **Quality Assessment**
   - Data completeness
   - Reliability by source

5. **Recommendations**
   - Best databases for future searches
   - Data gaps identified

### Export Formats:
- **Excel report**: Multi-sheet with all tables
- **PDF report**: With visualizations
- **CSV files**: Individual metric tables
- **JSON**: Structured data for reuse

---

## 🎯 Phase 6: Interactive Dashboard (Optional)

If needed, create interactive dashboard with:
- Filters: Year range, publisher, journal
- Dynamic visualizations
- Drill-down capabilities
- Export functionality

---

## 📊 Deliverables Checklist

### Data Files:
- [ ] `data/processed/consolidated_papers_all.csv` - All publishers merged (ALL 2,677 rows)
- [ ] `data/processed/papers_by_source/` - Individual source files (standardized)
- [ ] `data/processed/potential_duplicates.csv` - Flagged duplicate candidates (info only)
- [ ] `data/processed/asreview_ready.csv` - Formatted for ASReview import

### Statistical Reports:
- [ ] `results/overall_statistics.csv` - Summary metrics (all 2,677 papers)
- [ ] `results/publisher_comparison.csv` - Publisher analysis with counts
- [ ] `results/temporal_analysis.csv` - Year trends by source
- [ ] `results/journal_analysis.csv` - Top journals (top 50)
- [ ] `results/keyword_analysis.csv` - Keyword frequencies (if available)
- [ ] `results/author_analysis.csv` - Author statistics
- [ ] `results/citation_analysis.csv` - Citation metrics from all sources
- [ ] `results/data_quality_report.csv` - Completeness metrics per source
- [ ] `results/field_coverage_matrix.csv` - Which fields each source provides
- [ ] `results/potential_overlap_report.csv` - Duplicate candidates (info only)

### Visualizations:
- [ ] `figures/prisma_initial_diagram.png` - Pre-deduplication counts
- [ ] `figures/publisher_distribution_bar.png` - Papers per source
- [ ] `figures/publisher_distribution_pie.png` - Source percentages
- [ ] `figures/publication_trends_overall.png` - All sources combined
- [ ] `figures/publication_trends_by_source.png` - Stacked area chart
- [ ] `figures/top_journals_bar.png` - Top 30 journals
- [ ] `figures/keyword_wordcloud.png` - If keywords available
- [ ] `figures/keyword_frequency.png` - Top 50 keywords
- [ ] `figures/citation_distribution.png` - Histogram of citations
- [ ] `figures/top_cited_papers.png` - Top 20 most cited
- [ ] `figures/data_completeness_heatmap.png` - Field availability by source
- [ ] `figures/year_distribution_histogram.png` - Papers per year
- [ ] `figures/authors_per_paper.png` - Collaboration patterns

### Reports:
- [ ] `results/systematic_review_statistics.xlsx` - Multi-sheet Excel with all metrics
  - Sheet 1: Executive Summary
  - Sheet 2: Source Distribution
  - Sheet 3: Temporal Analysis
  - Sheet 4: Journal Analysis
  - Sheet 5: Citation Analysis
  - Sheet 6: Data Quality
  - Sheet 7: Field Coverage
  - Sheet 8: Potential Duplicates (info)
- [ ] `results/executive_summary.md` - Markdown summary with key findings
- [ ] `results/full_statistical_report.pdf` - Complete analysis with all charts (optional)

---

## 🔧 Implementation Notes

### Script Structure:
1. **`scripts/consolidate_excel.py`** - Load, standardize, merge all sheets (NO dedup)
2. **`scripts/analyze_sources.py`** - Publisher/source analysis
3. **`scripts/temporal_analysis.py`** - Year trends and publication patterns
4. **`scripts/citation_analysis.py`** - Citation metrics where available
5. **`scripts/quality_analysis.py`** - Data completeness and quality checks
6. **`scripts/generate_statistics.py`** - Generate all statistical reports
7. **`scripts/create_visualizations.py`** - Create all figures
8. **`scripts/generate_excel_report.py`** - Create comprehensive Excel report
9. **`scripts/run_full_analysis.py`** - Master script to run all phases
10. **`notebooks/systematic_review_analysis.ipynb`** - Interactive analysis notebook

### Key Considerations:
- **NO deduplication** - Keep all 2,677 records intact
- Handle different column names gracefully via mapping
- Track data provenance (which source/publisher)
- Preserve original data while standardizing
- Flag potential duplicates but don't remove them
- Prepare data for ASReview import (title, authors, abstract, keywords)
- Document all assumptions and transformations
- Make analysis reproducible
- Generate statistics on the FULL dataset (before any deduplication)

---

## ⏱️ Execution Timeline

1. **Phase 1**: ✅ COMPLETED (exploration)
2. **Phase 2**: 30-45 minutes (consolidation) - READY TO START
3. **Phase 3**: 45-60 minutes (statistics)
4. **Phase 4**: 30-45 minutes (visualization)
5. **Phase 5**: 30-45 minutes (reporting)

**Total Estimated Time**: 2.5-3.5 hours remaining

### Current Status:
- ✅ Virtual environment created (`.venv`)
- ✅ Dependencies installed
- ✅ Excel file inspected (9 sheets, 2,677 papers)
- ✅ Inspection summary saved
- ⏳ Ready for data consolidation (Phase 2)

---

## ✅ Approval & Next Steps

### Phase 1 Complete! ✅
- [x] Virtual environment created
- [x] Dependencies installed  
- [x] Excel file structure inspected
- [x] 9 sheets identified with 2,677 total papers
- [x] Analysis plan updated with actual data

### Ready for Phase 2: Data Consolidation

**What We'll Do Next:**
1. Load all 9 sheets into Python
2. Apply standardized column mapping
3. Merge into single DataFrame with 'source' tracking
4. Remove duplicates (DOI-based and title-based)
5. Clean and standardize data
6. Save consolidated dataset

### To Execute Phase 2-5:

**Option 1: Run complete analysis script**
```bash
source .venv/bin/activate
python scripts/run_full_analysis.py
```

**Option 2: Step-by-step in Jupyter notebook**
```bash
source .venv/bin/activate
jupyter notebook notebooks/excel_analysis.ipynb
```

**Option 3: Run phase by phase**
```bash
source .venv/bin/activate
python scripts/consolidate_data.py        # Phase 2
python scripts/generate_statistics.py     # Phase 3
python scripts/create_visualizations.py   # Phase 4
python scripts/generate_report.py         # Phase 5
```

### Before Proceeding - Review Checklist:
- [ ] **Review metrics**: Are all required statistics covered?
- [ ] **Add custom metrics**: Any specific analyses needed?
- [ ] **Visualization preferences**: Any specific chart types?
- [ ] **Report format**: Excel, PDF, or both?
- [ ] **Approve to proceed**: Ready to execute Phase 2?

---

**⚠️ AWAITING YOUR APPROVAL TO PROCEED WITH PHASE 2**

---

## 📝 Notes & Modifications

[Space for your notes, changes, or specific requirements]

