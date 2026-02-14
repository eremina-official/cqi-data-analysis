"""Helper functions for coffee data analysis."""

import pandas as pd
import os

def load_data(filepath='../data/coffee.csv'):
    """
    Load coffee data from CSV file.
    
    Args:
        filepath (str): Path to coffee.csv file
        
    Returns:
        pd.DataFrame: Loaded coffee dataset
    """
    return pd.read_csv(filepath)


def filter_countries_by_sample_count(df, min_samples=2):
    """
    Filter dataframe to include only countries with minimum sample count.
    
    Args:
        df (pd.DataFrame): Coffee dataset
        min_samples (int): Minimum number of samples required per country (default: 2)
        
    Returns:
        tuple: (filtered_dataframe, statistics_dict)
            - filtered_dataframe: DataFrame with only valid countries
            - statistics_dict: Dictionary with filtering information
    """
    country_counts = df['Location.Country'].value_counts()
    valid_countries = country_counts[country_counts >= min_samples].index
    df_filtered = df[df['Location.Country'].isin(valid_countries)].copy()
    
    stats = {
        'original_records': len(df),
        'filtered_records': len(df_filtered),
        'countries_removed': len(country_counts) - len(valid_countries),
        'countries_analyzed': len(valid_countries),
        'min_sample_threshold': min_samples
    }
    
    return df_filtered, stats


def print_filtering_summary(stats):
    """
    Print data filtering summary statistics.
    
    Args:
        stats (dict): Statistics dictionary from filter_countries_by_sample_count()
    """
    print(f"\nData Filtering:")
    print(f"  Original records:        {stats['original_records']}")
    print(f"  Records after filtering: {stats['filtered_records']}")
    print(f"  Countries removed:       {stats['countries_removed']}")
    print(f"  Countries analyzed:      {stats['countries_analyzed']}")


def get_quality_attributes():
    """
    Get list of quality attribute column names.
    
    Returns:
        list: Column names for quality attributes
    """
    return [
        'Data.Scores.Aroma',
        'Data.Scores.Flavor',
        'Data.Scores.Aftertaste',
        'Data.Scores.Acidity',
        'Data.Scores.Body',
        'Data.Scores.Balance',
        'Data.Scores.Uniformity',
        'Data.Scores.Sweetness',
        'Data.Scores.Total'
    ]


def ensure_output_directory(output_dir='../output'):
    """
    Ensure output directory exists.
    
    Args:
        output_dir (str): Path to output directory
    """
    os.makedirs(output_dir, exist_ok=True)
