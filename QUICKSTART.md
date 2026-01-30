# Quick Reference Card

## 🚀 Running the Analysis Pipeline

### Method 1: Shell Script (Easiest)
```bash
./run_analysis.sh
```

### Method 2: Python Script
```bash
source .venv/bin/activate
python scripts/run_full_analysis.py
```

### Method 3: Individual Phases
```bash
source .venv/bin/activate
python scripts/run_full_analysis.py --phase consolidate
python scripts/run_full_analysis.py --phase statistics
python scripts/run_full_analysis.py --phase visualize
python scripts/run_full_analysis.py --phase report
```

## 📁 Key Files

### Input
- `all conf papers.xls` - Multi-tab Excel file (place in repo root)

### Outputs
| File | Description |
|------|-------------|
| `data/processed/consolidated_papers_all.csv` | All 2,677 papers combined |
| `data/processed/asreview_ready.csv` | ASReview import format |
| `results/systematic_review_statistics.xlsx` | Complete Excel workbook |
| `results/executive_summary.md` | Key findings summary |
| `results/potential_duplicates.csv` | Flagged duplicate records |
| `figures/*.png` | 13+ visualizations |

## 📊 Analysis Coverage

### Statistics Generated
1. Overall statistics (total papers, date range, completeness)
2. Source distribution (9 sources)
3. Temporal trends (publication over time)
4. Top 50 journals
5. Citation analysis (Google Scholar, IEEE, Taylor & Francis)
6. Top 50 most-cited papers
7. Author collaboration patterns
8. Top 50 keywords
9. Data quality matrix
10. Potential duplicates (DOI + title similarity)

### Visualizations Generated
1. Source distribution (bar chart)
2. Source distribution (pie chart)
3. Publications over time (line chart)
4. Publications by source (stacked area)
5. Publication year histogram
6. Top 30 journals (horizontal bar)
7. Citation distribution histogram
8. Top 20 cited papers
9. Data completeness heatmap
10. Authors per paper distribution
11. Top 50 keywords bar chart
12. Keyword word cloud (optional)

## 🔧 Common Commands

### View Executive Summary
```bash
cat results/executive_summary.md
# or
open results/executive_summary.md
```

### Open Excel Report
```bash
open results/systematic_review_statistics.xlsx
```

### Inspect Excel File
```bash
python scripts/inspect_excel.py
```

### View Figures
```bash
open figures/
```

## 📈 Data Sources (9 Total)

| Source | Papers | Key Fields |
|--------|--------|------------|
| IEEE | 1,302 | Title, Authors, Journal, Year, DOI, Citations |
| ACM Digital Library | 722 | Title, Authors, Publication, Year, DOI |
| medpub (PubMed) | 271 | Title, Authors, Journal, Year, PMID |
| Google Scholar | 200 | Title, Authors, Source, Year, Citations |
| Taylor & Francis | 107 | Title, Author, Journal, Year, DOI |
| Arxiv | 29 | Title, Authors, Category, Year, Abstract |
| NeuralPS | 18 | Title, Authors, Conference, Year |
| CVPR | 16 | Title, Authors, Year, Abstract |
| MICCAI | 12 | Title, Authors, Conference, Year, DOI |

## 🔗 ASReview Workflow

1. **Generate data**: Run analysis pipeline
2. **Import file**: `data/processed/asreview_ready.csv`
3. **Review duplicates**: Check `results/potential_duplicates.csv`
4. **Screen papers**: Use ASReview AI-assisted screening
5. **Export results**: Get included/excluded papers
6. **Re-analyze**: Use this pipeline on selected papers

## 🐛 Troubleshooting

### Virtual Environment Issues
```bash
# Recreate environment
rm -rf .venv
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### Missing Excel File
- Place `all conf papers.xls` in repository root
- Verify it's .xls format (not .xlsx)

### Import Errors
```bash
# Install missing packages
pip install pandas numpy matplotlib seaborn openpyxl xlrd wordcloud
```

### Permission Issues
```bash
# Make script executable
chmod +x run_analysis.sh
```

## 📝 File Locations

```
Repository Root
├── all conf papers.xls          (INPUT - your Excel file)
├── run_analysis.sh              (RUNNER - shell script)
├── data/
│   └── processed/               (OUTPUT - consolidated data)
├── results/                     (OUTPUT - statistics & reports)
├── figures/                     (OUTPUT - visualizations)
└── scripts/
    └── run_full_analysis.py     (RUNNER - Python script)
```

## ⏱️ Typical Runtime

- **Phase 1** (Consolidation): ~10-30 seconds
- **Phase 2** (Statistics): ~20-40 seconds
- **Phase 3** (Visualizations): ~30-60 seconds
- **Phase 4** (Reporting): ~10-20 seconds
- **Total**: ~1-2 minutes

## 📋 Checklist

Before running:
- [ ] Virtual environment created (`.venv/`)
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Excel file in place (`all conf papers.xls`)
- [ ] Script executable (`chmod +x run_analysis.sh`)

After running:
- [ ] Check `results/executive_summary.md`
- [ ] Review `results/systematic_review_statistics.xlsx`
- [ ] Examine figures in `figures/`
- [ ] Verify `data/processed/asreview_ready.csv`
- [ ] Review `results/potential_duplicates.csv`

## 🎯 Key Features

✅ No automatic deduplication (preserves all 2,677 records)
✅ Flags duplicates for manual review
✅ ASReview-ready output format
✅ Comprehensive statistics (10+ reports)
✅ Rich visualizations (13+ figures)
✅ Multi-source support (9 different sources)
✅ Citation analysis (3 sources)
✅ Data quality assessment
✅ Customizable column mappings
✅ Boilerplate template for any systematic review

## 📞 Quick Help

**Question**: Pipeline failed?
**Answer**: Check error messages, ensure .venv activated, verify Excel file exists

**Question**: Missing fields in output?
**Answer**: Normal - not all sources have all fields (see data quality report)

**Question**: How to add new sources?
**Answer**: Edit `scripts/consolidate_excel.py` column_mappings dictionary

**Question**: How to customize visualizations?
**Answer**: Edit `scripts/create_visualizations.py` plot functions

**Question**: Import to ASReview?
**Answer**: Use `data/processed/asreview_ready.csv` - has title, abstract, authors, keywords

---

**For detailed information, see `README.md` and `docs/analysis_plan.md`**
