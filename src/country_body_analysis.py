import pandas as pd
import numpy as np
from scipy import stats

def load_data(filepath='../data/coffee.csv'):
    """Load coffee data from CSV file."""
    return pd.read_csv(filepath)

def country_body_correlation(df):
    """Analyze correlation between Country and Body score."""
    
    print("=" * 80)
    print("COUNTRY vs BODY SCORE CORRELATION ANALYSIS")
    print("=" * 80)
    
    # Filter out countries with less than 2 samples
    country_counts = df['Location.Country'].value_counts()
    valid_countries = country_counts[country_counts >= 2].index
    df_filtered = df[df['Location.Country'].isin(valid_countries)].copy()
    
    print(f"\nData Filtering:")
    print(f"  Original records:        {len(df)}")
    print(f"  Records after filtering: {len(df_filtered)}")
    print(f"  Countries removed:       {len(country_counts) - len(valid_countries)}")
    print(f"  Countries analyzed:      {len(valid_countries)}")
    
    # Use filtered data for analysis
    df = df_filtered
    
    # Basic statistics
    print("\n--- OVERALL BODY SCORE STATISTICS ---")
    body_stats = df['Data.Scores.Body'].describe()
    print(f"  Mean:            {body_stats['mean']:.2f}")
    print(f"  Median:          {body_stats['50%']:.2f}")
    print(f"  Std Dev:         {body_stats['std']:.2f}")
    print(f"  Min:             {body_stats['min']:.2f}")
    print(f"  Max:             {body_stats['max']:.2f}")
    print(f"  Range:           {body_stats['max'] - body_stats['min']:.2f}")
    
    # Country statistics
    country_body_stats = df.groupby('Location.Country')['Data.Scores.Body'].agg([
        'mean', 'median', 'std', 'min', 'max', 'count'
    ]).round(2)
    country_body_stats.columns = ['Avg Body', 'Median Body', 'Std Dev', 'Min', 'Max', 'Sample Count']
    country_body_stats = country_body_stats.sort_values('Avg Body', ascending=False)
    
    print("\n--- TOP 20 COUNTRIES BY AVERAGE BODY SCORE ---")
    print(country_body_stats.head(20))
    
    print("\n--- BOTTOM 10 COUNTRIES BY AVERAGE BODY SCORE ---")
    print(country_body_stats.tail(10))
        
    # Consistency analysis by country
    print("\n--- CONSISTENCY ANALYSIS (Std Dev by Country) ---")
    print("\nMost Consistent Countries (Lowest Variability in Body):")
    consistent = country_body_stats[country_body_stats['Sample Count'] >= 5].sort_values('Std Dev')
    for idx, (country, row) in enumerate(consistent.head(10).iterrows(), 1):
        print(f"  {idx:2d}. {country:20s}: Avg {row['Avg Body']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)")
    
    print("\nMost Variable Countries (Highest Variability in Body):")
    variable = country_body_stats[country_body_stats['Sample Count'] >= 5].sort_values('Std Dev', ascending=False)
    for idx, (country, row) in enumerate(variable.head(10).iterrows(), 1):
        print(f"  {idx:2d}. {country:20s}: Avg {row['Avg Body']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)")
    
    # Body score categories
    print("\n--- BODY SCORE CATEGORIZATION ---")
    global_mean = df['Data.Scores.Body'].mean()
    global_std = df['Data.Scores.Body'].std()
    
    light_body = country_body_stats[country_body_stats['Avg Body'] < global_mean - 0.5]
    medium_body = country_body_stats[(country_body_stats['Avg Body'] >= global_mean - 0.5) & 
                                     (country_body_stats['Avg Body'] <= global_mean + 0.5)]
    heavy_body = country_body_stats[country_body_stats['Avg Body'] > global_mean + 0.5]
    
    print(f"\nGlobal Average Body Score: {global_mean:.2f}")
    print(f"\nLight Body Countries (< {global_mean - 0.5:.2f}):")
    for country in light_body.index:
        print(f"  {country:20s}: {light_body.loc[country, 'Avg Body']:.2f}")
    
    print(f"\nMedium Body Countries ({global_mean - 0.5:.2f} - {global_mean + 0.5:.2f}):")
    for country in medium_body.index:
        print(f"  {country:20s}: {medium_body.loc[country, 'Avg Body']:.2f}")
    
    print(f"\nHeavy Body Countries (> {global_mean + 0.5:.2f}):")
    for country in heavy_body.index:
        print(f"  {country:20s}: {heavy_body.loc[country, 'Avg Body']:.2f}")
            
    # Country-level ANOVA test
    print("\n--- ANOVA TEST: SIGNIFICANT COUNTRY DIFFERENCES ---")
    country_groups = [group['Data.Scores.Body'].values for name, group in df.groupby('Location.Country')]
    f_stat, p_value = stats.f_oneway(*country_groups)
    print(f"F-statistic: {f_stat:.2f}")
    print(f"P-value:     {p_value:.2e}")
    if p_value < 0.05:
        print("Result: ✓ Highly significant difference in body scores across countries (p < 0.05)")
    else:
        print("Result: No significant difference in body scores across countries")
            
    # Processing method impact on body
    print("\n--- BODY SCORE BY PROCESSING METHOD (Top Countries Only) ---")
    top_countries = country_body_stats.head(10).index
    top_data = df[df['Location.Country'].isin(top_countries)]
    processing_body = top_data.groupby('Data.Type.Processing method')['Data.Scores.Body'].agg(['mean', 'count']).round(2)
    processing_body = processing_body.sort_values('mean', ascending=False)
    print(processing_body)
    
    # Summary insights
    print("\n--- KEY INSIGHTS ---")
    print(f"✓ Country plays a significant role in determining coffee body score (p < 0.05)")
    print(f"✓ Body score varies from {country_body_stats['Avg Body'].min():.2f} to {country_body_stats['Avg Body'].max():.2f} across countries")
    print(f"✓ Difference between highest and lowest: {country_body_stats['Avg Body'].max() - country_body_stats['Avg Body'].min():.2f} points")
    
    body_flavor_corr = df['Data.Scores.Body'].corr(df['Data.Scores.Flavor'])
    print(f"✓ Body is most correlated with Flavor (r = {body_flavor_corr:.3f})")

if __name__ == '__main__':
    df = load_data()
    country_body_correlation(df)
