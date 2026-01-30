#!/usr/bin/env python3
"""
Master script to run complete systematic review analysis pipeline.

Usage:
    python scripts/run_full_analysis.py
    
Or run individual phases:
    python scripts/run_full_analysis.py --phase consolidate
    python scripts/run_full_analysis.py --phase statistics
    python scripts/run_full_analysis.py --phase visualize
    python scripts/run_full_analysis.py --phase report
"""

import sys
import argparse
from pathlib import Path
from datetime import datetime

# Add scripts directory to path
sys.path.insert(0, str(Path(__file__).parent))

# Import phase modules
import consolidate_excel
import generate_statistics
import create_visualizations
import generate_excel_report


def print_header(title):
    """Print formatted header."""
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")


def run_phase_1_consolidation():
    """Phase 1: Data Consolidation."""
    print_header("PHASE 1: DATA CONSOLIDATION")
    
    excel_file = 'all conf papers.xls'
    
    if not Path(excel_file).exists():
        print(f"ERROR: Excel file not found: {excel_file}")
        return False
    
    try:
        # Consolidate all sheets
        df_consolidated = consolidate_excel.consolidate_all_sheets(excel_file)
        
        # Generate source summary
        summary = consolidate_excel.generate_source_summary(df_consolidated)
        
        # Save all outputs
        consolidate_excel.save_consolidated_data(df_consolidated)
        
        # Save summary
        Path('results').mkdir(exist_ok=True)
        summary.to_csv('results/source_distribution.csv')
        
        print(f"\n✓ Phase 1 completed successfully")
        print(f"  - Consolidated {len(df_consolidated)} papers from {df_consolidated['source'].nunique()} sources")
        print(f"  - Files saved to: data/processed/")
        
        return True
    
    except Exception as e:
        print(f"\n✗ Phase 1 failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_phase_2_statistics():
    """Phase 2: Statistical Analysis."""
    print_header("PHASE 2: STATISTICAL ANALYSIS")
    
    if not Path('data/processed/consolidated_papers_all.csv').exists():
        print("ERROR: Consolidated data not found. Please run Phase 1 first.")
        return False
    
    try:
        generate_statistics.save_all_statistics()
        
        print(f"\n✓ Phase 2 completed successfully")
        print(f"  - All statistical reports generated")
        print(f"  - Files saved to: results/")
        
        return True
    
    except Exception as e:
        print(f"\n✗ Phase 2 failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_phase_3_visualization():
    """Phase 3: Create Visualizations."""
    print_header("PHASE 3: CREATE VISUALIZATIONS")
    
    if not Path('data/processed/consolidated_papers_all.csv').exists():
        print("ERROR: Consolidated data not found. Please run Phase 1 first.")
        return False
    
    try:
        create_visualizations.create_all_visualizations()
        
        print(f"\n✓ Phase 3 completed successfully")
        print(f"  - All visualizations created")
        print(f"  - Files saved to: figures/")
        
        return True
    
    except Exception as e:
        print(f"\n✗ Phase 3 failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_phase_4_reporting():
    """Phase 4: Generate Final Reports."""
    print_header("PHASE 4: GENERATE FINAL REPORTS")
    
    if not Path('data/processed/consolidated_papers_all.csv').exists():
        print("ERROR: Consolidated data not found. Please run Phase 1 first.")
        return False
    
    try:
        import pandas as pd
        
        # Load data
        df = pd.read_csv('data/processed/consolidated_papers_all.csv')
        
        # Generate Excel report
        generate_excel_report.generate_excel_report()
        
        # Generate Markdown summary
        generate_excel_report.generate_markdown_summary(df)
        
        print(f"\n✓ Phase 4 completed successfully")
        print(f"  - Excel report: results/systematic_review_statistics.xlsx")
        print(f"  - Markdown summary: results/executive_summary.md")
        
        return True
    
    except Exception as e:
        print(f"\n✗ Phase 4 failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def run_all_phases():
    """Run all phases of the analysis pipeline."""
    print_header("SYSTEMATIC REVIEW ANALYSIS PIPELINE")
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    start_time = datetime.now()
    
    phases = [
        ("Consolidation", run_phase_1_consolidation),
        ("Statistics", run_phase_2_statistics),
        ("Visualization", run_phase_3_visualization),
        ("Reporting", run_phase_4_reporting),
    ]
    
    results = {}
    
    for phase_name, phase_func in phases:
        phase_start = datetime.now()
        success = phase_func()
        phase_duration = (datetime.now() - phase_start).total_seconds()
        
        results[phase_name] = {
            'success': success,
            'duration': phase_duration
        }
        
        if not success:
            print(f"\n{'='*70}")
            print(f"  PIPELINE STOPPED: {phase_name} phase failed")
            print(f"{'='*70}\n")
            break
    
    # Print summary
    total_duration = (datetime.now() - start_time).total_seconds()
    
    print_header("ANALYSIS PIPELINE SUMMARY")
    
    print("Phase Results:")
    for phase_name, result in results.items():
        status = "✓ SUCCESS" if result['success'] else "✗ FAILED"
        duration = f"{result['duration']:.1f}s"
        print(f"  {phase_name:.<30} {status:>15} ({duration})")
    
    print(f"\nTotal Time: {total_duration:.1f} seconds ({total_duration/60:.1f} minutes)")
    print(f"End Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    all_success = all(r['success'] for r in results.values())
    
    if all_success:
        print(f"\n{'='*70}")
        print(f"  🎉 ALL PHASES COMPLETED SUCCESSFULLY!")
        print(f"{'='*70}")
        print(f"\nGenerated Outputs:")
        print(f"  📁 Data: data/processed/")
        print(f"  📊 Statistics: results/*.csv")
        print(f"  📈 Visualizations: figures/*.png")
        print(f"  📄 Excel Report: results/systematic_review_statistics.xlsx")
        print(f"  📝 Summary: results/executive_summary.md")
        print(f"\nNext Steps:")
        print(f"  1. Review the executive summary: results/executive_summary.md")
        print(f"  2. Open Excel report: results/systematic_review_statistics.xlsx")
        print(f"  3. Import to ASReview: data/processed/asreview_ready.csv")
        print(f"\n")
    else:
        print(f"\n{'='*70}")
        print(f"  ⚠️  PIPELINE COMPLETED WITH ERRORS")
        print(f"{'='*70}\n")
    
    return all_success


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description='Run systematic review analysis pipeline',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        '--phase',
        choices=['consolidate', 'statistics', 'visualize', 'report', 'all'],
        default='all',
        help='Run specific phase or all phases (default: all)'
    )
    
    args = parser.parse_args()
    
    phase_map = {
        'consolidate': run_phase_1_consolidation,
        'statistics': run_phase_2_statistics,
        'visualize': run_phase_3_visualization,
        'report': run_phase_4_reporting,
        'all': run_all_phases
    }
    
    success = phase_map[args.phase]()
    
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
