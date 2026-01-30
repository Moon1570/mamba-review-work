"""
Data loading utilities for systematic review.
Supports loading papers from various formats: CSV, BibTeX, RIS, Excel.
"""

import pandas as pd
import re
from pathlib import Path
from typing import Union, List, Dict


class PaperDataLoader:
    """Load and standardize paper data from various formats."""
    
    def __init__(self, data_path: Union[str, Path]):
        """
        Initialize data loader.
        
        Args:
            data_path: Path to the data file
        """
        self.data_path = Path(data_path)
        self.df = None
        
    def load_csv(self, encoding='utf-8', **kwargs) -> pd.DataFrame:
        """
        Load papers from CSV file.
        
        Args:
            encoding: File encoding (default: utf-8)
            **kwargs: Additional arguments passed to pd.read_csv
            
        Returns:
            DataFrame with paper data
        """
        self.df = pd.read_csv(self.data_path, encoding=encoding, **kwargs)
        return self.df
    
    def load_excel(self, sheet_name=0, **kwargs) -> pd.DataFrame:
        """
        Load papers from Excel file.
        
        Args:
            sheet_name: Name or index of sheet to load
            **kwargs: Additional arguments passed to pd.read_excel
            
        Returns:
            DataFrame with paper data
        """
        self.df = pd.read_excel(self.data_path, sheet_name=sheet_name, **kwargs)
        return self.df
    
    def load_bibtex(self) -> pd.DataFrame:
        """
        Load papers from BibTeX file.
        
        Returns:
            DataFrame with paper data
        """
        with open(self.data_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split into individual entries
        entries = re.split(r'@\w+\{', content)[1:]
        
        papers = []
        for entry in entries:
            paper = {}
            # Extract citation key
            paper['citation_key'] = entry.split(',', 1)[0].strip()
            
            # Extract fields
            fields = re.findall(r'(\w+)\s*=\s*\{([^}]*)\}', entry)
            for field, value in fields:
                paper[field.lower()] = value.strip()
            
            papers.append(paper)
        
        self.df = pd.DataFrame(papers)
        return self.df
    
    def standardize_columns(self, column_mapping: Dict[str, str] = None) -> pd.DataFrame:
        """
        Standardize column names to common schema.
        
        Common columns: title, authors, year, journal, doi, abstract, keywords
        
        Args:
            column_mapping: Dictionary mapping current column names to standard names
            
        Returns:
            DataFrame with standardized columns
        """
        if column_mapping:
            self.df = self.df.rename(columns=column_mapping)
        
        # Common standardizations
        default_mapping = {
            'Title': 'title',
            'Authors': 'authors',
            'Author': 'authors',
            'Year': 'year',
            'Publication Year': 'year',
            'Journal': 'journal',
            'Source': 'journal',
            'DOI': 'doi',
            'Abstract': 'abstract',
            'Keywords': 'keywords'
        }
        
        self.df = self.df.rename(columns=default_mapping)
        return self.df
    
    def save_processed(self, output_path: Union[str, Path], **kwargs):
        """
        Save processed data to CSV.
        
        Args:
            output_path: Path to save the processed data
            **kwargs: Additional arguments passed to to_csv
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        self.df.to_csv(output_path, index=False, **kwargs)
        print(f"Saved processed data to {output_path}")


def merge_datasets(dataframes: List[pd.DataFrame], source_labels: List[str] = None) -> pd.DataFrame:
    """
    Merge multiple datasets and track their sources.
    
    Args:
        dataframes: List of DataFrames to merge
        source_labels: Labels for each source (e.g., ['Scopus', 'PubMed', 'Web of Science'])
        
    Returns:
        Combined DataFrame with source column
    """
    if source_labels is None:
        source_labels = [f"Source_{i+1}" for i in range(len(dataframes))]
    
    combined = []
    for df, label in zip(dataframes, source_labels):
        df_copy = df.copy()
        df_copy['source'] = label
        combined.append(df_copy)
    
    return pd.concat(combined, ignore_index=True)
