"""
Data cleaning utilities for systematic review.
Handles deduplication, missing values, and data validation.
"""

import pandas as pd
import numpy as np
from typing import List, Optional
import re


class PaperDataCleaner:
    """Clean and deduplicate paper datasets."""
    
    def __init__(self, df: pd.DataFrame):
        """
        Initialize cleaner with a DataFrame.
        
        Args:
            df: DataFrame containing paper data
        """
        self.df = df.copy()
        self.removed_duplicates = []
        
    def remove_duplicates_by_doi(self) -> pd.DataFrame:
        """
        Remove duplicates based on DOI.
        
        Returns:
            DataFrame with duplicates removed
        """
        if 'doi' not in self.df.columns:
            print("Warning: 'doi' column not found. Skipping DOI-based deduplication.")
            return self.df
        
        # Remove rows with empty DOI first
        df_with_doi = self.df[self.df['doi'].notna() & (self.df['doi'] != '')]
        df_without_doi = self.df[self.df['doi'].isna() | (self.df['doi'] == '')]
        
        # Track duplicates
        before_count = len(df_with_doi)
        df_with_doi = df_with_doi.drop_duplicates(subset=['doi'], keep='first')
        after_count = len(df_with_doi)
        
        removed = before_count - after_count
        if removed > 0:
            print(f"Removed {removed} duplicates based on DOI")
        
        # Combine back
        self.df = pd.concat([df_with_doi, df_without_doi], ignore_index=True)
        return self.df
    
    def remove_duplicates_by_title(self, similarity_threshold: float = 0.9) -> pd.DataFrame:
        """
        Remove duplicates based on title similarity.
        
        Args:
            similarity_threshold: Threshold for considering titles as duplicates (0-1)
            
        Returns:
            DataFrame with duplicates removed
        """
        if 'title' not in self.df.columns:
            print("Warning: 'title' column not found. Skipping title-based deduplication.")
            return self.df
        
        # Normalize titles
        self.df['title_normalized'] = self.df['title'].apply(self._normalize_title)
        
        # Remove exact duplicates
        before_count = len(self.df)
        self.df = self.df.drop_duplicates(subset=['title_normalized'], keep='first')
        after_count = len(self.df)
        
        removed = before_count - after_count
        if removed > 0:
            print(f"Removed {removed} duplicates based on title")
        
        # Drop temporary column
        self.df = self.df.drop(columns=['title_normalized'])
        
        return self.df
    
    @staticmethod
    def _normalize_title(title: str) -> str:
        """
        Normalize title for comparison.
        
        Args:
            title: Original title
            
        Returns:
            Normalized title
        """
        if pd.isna(title):
            return ''
        
        # Convert to lowercase
        title = str(title).lower()
        
        # Remove punctuation and extra spaces
        title = re.sub(r'[^\w\s]', '', title)
        title = re.sub(r'\s+', ' ', title)
        
        return title.strip()
    
    def remove_missing_essential_fields(self, essential_fields: List[str] = None) -> pd.DataFrame:
        """
        Remove papers missing essential fields.
        
        Args:
            essential_fields: List of columns that must have values
            
        Returns:
            DataFrame with incomplete entries removed
        """
        if essential_fields is None:
            essential_fields = ['title']
        
        before_count = len(self.df)
        
        for field in essential_fields:
            if field in self.df.columns:
                self.df = self.df[self.df[field].notna() & (self.df[field] != '')]
        
        after_count = len(self.df)
        removed = before_count - after_count
        
        if removed > 0:
            print(f"Removed {removed} papers missing essential fields")
        
        return self.df
    
    def clean_year_column(self, year_column: str = 'year') -> pd.DataFrame:
        """
        Clean and standardize year values.
        
        Args:
            year_column: Name of the year column
            
        Returns:
            DataFrame with cleaned year values
        """
        if year_column not in self.df.columns:
            print(f"Warning: '{year_column}' column not found.")
            return self.df
        
        def extract_year(value):
            if pd.isna(value):
                return np.nan
            
            # Extract 4-digit year
            match = re.search(r'\b(19|20)\d{2}\b', str(value))
            if match:
                return int(match.group())
            
            return np.nan
        
        self.df[year_column] = self.df[year_column].apply(extract_year)
        
        return self.df
    
    def filter_by_year_range(self, start_year: Optional[int] = None, 
                            end_year: Optional[int] = None,
                            year_column: str = 'year') -> pd.DataFrame:
        """
        Filter papers by year range.
        
        Args:
            start_year: Earliest year to include
            end_year: Latest year to include
            year_column: Name of the year column
            
        Returns:
            Filtered DataFrame
        """
        if year_column not in self.df.columns:
            print(f"Warning: '{year_column}' column not found.")
            return self.df
        
        before_count = len(self.df)
        
        if start_year is not None:
            self.df = self.df[self.df[year_column] >= start_year]
        
        if end_year is not None:
            self.df = self.df[self.df[year_column] <= end_year]
        
        after_count = len(self.df)
        removed = before_count - after_count
        
        if removed > 0:
            print(f"Removed {removed} papers outside year range")
        
        return self.df
    
    def get_summary_stats(self) -> dict:
        """
        Get summary statistics of the dataset.
        
        Returns:
            Dictionary with summary statistics
        """
        stats = {
            'total_papers': len(self.df),
            'columns': list(self.df.columns),
            'missing_values': self.df.isnull().sum().to_dict()
        }
        
        if 'year' in self.df.columns:
            stats['year_range'] = (
                int(self.df['year'].min()) if self.df['year'].notna().any() else None,
                int(self.df['year'].max()) if self.df['year'].notna().any() else None
            )
        
        if 'source' in self.df.columns:
            stats['papers_by_source'] = self.df['source'].value_counts().to_dict()
        
        return stats
