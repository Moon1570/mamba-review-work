#!/bin/bash

# Systematic Review Analysis Pipeline Runner
# This script activates the virtual environment and runs the full analysis

# Colors for output
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Systematic Review Analysis Pipeline  ${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo -e "${RED}Error: Virtual environment not found!${NC}"
    echo "Please run: python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Check if Excel file exists
if [ ! -f "all conf papers.xls" ]; then
    echo -e "${RED}Error: Excel file 'all conf papers.xls' not found!${NC}"
    echo "Please place your Excel file in the repository root."
    exit 1
fi

# Activate virtual environment
echo -e "${GREEN}✓ Activating virtual environment...${NC}"
source .venv/bin/activate

# Check if pandas is installed
python -c "import pandas" 2>/dev/null
if [ $? -ne 0 ]; then
    echo -e "${RED}Error: Required packages not installed!${NC}"
    echo "Please run: pip install -r requirements.txt"
    exit 1
fi

# Run the analysis
echo -e "${GREEN}✓ Starting analysis pipeline...${NC}"
echo ""

python scripts/run_full_analysis.py "$@"

# Check exit status
if [ $? -eq 0 ]; then
    echo ""
    echo -e "${GREEN}========================================${NC}"
    echo -e "${GREEN}  Analysis completed successfully! 🎉${NC}"
    echo -e "${GREEN}========================================${NC}"
    echo ""
    echo "Generated outputs:"
    echo "  📁 Data: data/processed/"
    echo "  📊 Statistics: results/*.csv"
    echo "  📈 Visualizations: figures/*.png"
    echo "  📄 Excel Report: results/systematic_review_statistics.xlsx"
    echo "  📝 Summary: results/executive_summary.md"
    echo ""
    echo "Next steps:"
    echo "  1. Review: cat results/executive_summary.md"
    echo "  2. Open: open results/systematic_review_statistics.xlsx"
    echo "  3. Import to ASReview: data/processed/asreview_ready.csv"
else
    echo ""
    echo -e "${RED}========================================${NC}"
    echo -e "${RED}  Analysis failed! ⚠️${NC}"
    echo -e "${RED}========================================${NC}"
    echo ""
    echo "Please check the error messages above."
fi
