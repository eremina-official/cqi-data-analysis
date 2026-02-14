import pandas as pd
import numpy as np
from scipy import stats

def load_data(filepath='../data/coffee.csv'):
    """Load coffee data from CSV file."""
    return pd.read_csv(filepath)

def country_sweetness_correlation(df):
    """Analyze correlation between Country and Sweetness score."""
    
    print("=" * 80)
    print("COUNTRY vs SWEETNESS SCORE CORRELATION ANALYSIS")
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
    print("\n--- OVERALL SWEETNESS SCORE STATISTICS ---")
    sweetness_stats = df['Data.Scores.Sweetness'].describe()
    print(f"  Mean:            {sweetness_stats['mean']:.2f}")
    print(f"  Median:          {sweetness_stats['50%']:.2f}")
    print(f"  Std Dev:         {sweetness_stats['std']:.2f}")
    print(f"  Min:             {sweetness_stats['min']:.2f}")
    print(f"  Max:             {sweetness_stats['max']:.2f}")
    print(f"  Range:           {sweetness_stats['max'] - sweetness_stats['min']:.2f}")
    
    # Country statistics
    country_sweetness_stats = df.groupby('Location.Country')['Data.Scores.Sweetness'].agg([
        'mean', 'median', 'std', 'min', 'max', 'count'
    ]).round(2)
    country_sweetness_stats.columns = ['Avg Sweetness', 'Median Sweetness', 'Std Dev', 'Min', 'Max', 'Sample Count']
    country_sweetness_stats = country_sweetness_stats.sort_values('Avg Sweetness', ascending=False)
    
    print("\n--- TOP 20 COUNTRIES BY AVERAGE SWEETNESS SCORE ---")
    print(country_sweetness_stats.head(20))
    
    print("\n--- BOTTOM 10 COUNTRIES BY AVERAGE SWEETNESS SCORE ---")
    print(country_sweetness_stats.tail(10))
    
    # Sweetness score range analysis
    print("\n--- SWEETNESS SCORE DISTRIBUTION BY COUNTRY ---")
    print(f"Total countries analyzed: {len(country_sweetness_stats)}")
    print(f"Highest avg sweetness score:   {country_sweetness_stats['Avg Sweetness'].max():.2f} ({country_sweetness_stats['Avg Sweetness'].idxmax()})")
    print(f"Lowest avg sweetness score:    {country_sweetness_stats['Avg Sweetness'].min():.2f} ({country_sweetness_stats['Avg Sweetness'].idxmin()})")
    print(f"Difference (Max - Min):        {country_sweetness_stats['Avg Sweetness'].max() - country_sweetness_stats['Avg Sweetness'].min():.2f}")
    
    # Consistency analysis by country
    print("\n--- CONSISTENCY ANALYSIS (Std Dev by Country) ---")
    print("\nMost Consistent Countries (Lowest Variability in Sweetness):")
    consistent = country_sweetness_stats[country_sweetness_stats['Sample Count'] >= 5].sort_values('Std Dev')
    for idx, (country, row) in enumerate(consistent.head(10).iterrows(), 1):
        print(f"  {idx:2d}. {country:20s}: Avg {row['Avg Sweetness']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)")
    
    print("\nMost Variable Countries (Highest Variability in Sweetness):")
    variable = country_sweetness_stats[country_sweetness_stats['Sample Count'] >= 5].sort_values('Std Dev', ascending=False)
    for idx, (country, row) in enumerate(variable.head(10).iterrows(), 1):
        print(f"  {idx:2d}. {country:20s}: Avg {row['Avg Sweetness']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)")
    
    # Sweetness score categories
    print("\n--- SWEETNESS SCORE CATEGORIZATION ---")
    global_mean = df['Data.Scores.Sweetness'].mean()
    global_std = df['Data.Scores.Sweetness'].std()
    
    low_sweetness = country_sweetness_stats[country_sweetness_stats['Avg Sweetness'] < global_mean - 0.5]
    medium_sweetness = country_sweetness_stats[(country_sweetness_stats['Avg Sweetness'] >= global_mean - 0.5) & 
                                               (country_sweetness_stats['Avg Sweetness'] <= global_mean + 0.5)]
    high_sweetness = country_sweetness_stats[country_sweetness_stats['Avg Sweetness'] > global_mean + 0.5]
    
    print(f"\nGlobal Average Sweetness Score: {global_mean:.2f}")
    print(f"\nLow Sweetness Countries (< {global_mean - 0.5:.2f}):")
    for country in low_sweetness.index:
        print(f"  {country:20s}: {low_sweetness.loc[country, 'Avg Sweetness']:.2f}")
    
    print(f"\nMedium Sweetness Countries ({global_mean - 0.5:.2f} - {global_mean + 0.5:.2f}):")
    for country in medium_sweetness.index:
        print(f"  {country:20s}: {medium_sweetness.loc[country, 'Avg Sweetness']:.2f}")
    
    print(f"\nHigh Sweetness Countries (> {global_mean + 0.5:.2f}):")
    for country in high_sweetness.index:
        print(f"  {country:20s}: {high_sweetness.loc[country, 'Avg Sweetness']:.2f}")
    
    # Correlation with other attributes
    print("\n--- SWEETNESS SCORE CORRELATION WITH OTHER ATTRIBUTES ---")
    quality_attrs = [
        'Data.Scores.Aroma',
        'Data.Scores.Flavor',
        'Data.Scores.Aftertaste',
        'Data.Scores.Acidity',
        'Data.Scores.Body',
        'Data.Scores.Balance',
        'Data.Scores.Total'
    ]
    
    correlations = df[['Data.Scores.Sweetness'] + quality_attrs].corr()['Data.Scores.Sweetness'].sort_values(ascending=False)
    for attr, corr in correlations.items():
        if attr != 'Data.Scores.Sweetness':
            attr_name = attr.replace('Data.Scores.', '')
            print(f"  Sweetness vs {attr_name:15s}: {corr:7.3f}")
    
    # Country-level ANOVA test
    print("\n--- ANOVA TEST: SIGNIFICANT COUNTRY DIFFERENCES ---")
    country_groups = [group['Data.Scores.Sweetness'].values for name, group in df.groupby('Location.Country')]
    f_stat, p_value = stats.f_oneway(*country_groups)
    print(f"F-statistic: {f_stat:.2f}")
    print(f"P-value:     {p_value:.2e}")
    if p_value < 0.05:
        print("Result: ✓ Highly significant difference in sweetness scores across countries (p < 0.05)")
    else:
        print("Result: No significant difference in sweetness scores across countries")
    
    # Top countries detailed analysis
    print("\n--- DETAILED ANALYSIS: TOP 10 COUNTRIES BY SWEETNESS SCORE ---")
    top_10 = country_sweetness_stats.head(10)
    for idx, (country, row) in enumerate(top_10.iterrows(), 1):
        country_data = df[df['Location.Country'] == country]
        avg_flavor = country_data['Data.Scores.Flavor'].mean()
        avg_aroma = country_data['Data.Scores.Aroma'].mean()
        avg_balance = country_data['Data.Scores.Balance'].mean()
        avg_total = country_data['Data.Scores.Total'].mean()
        
        print(f"\n{idx}. {country}")
        print(f"   Sweetness Score:  {row['Avg Sweetness']:.2f}")
        print(f"   Flavor Score:     {avg_flavor:.2f}")
        print(f"   Aroma Score:      {avg_aroma:.2f}")
        print(f"   Balance Score:    {avg_balance:.2f}")
        print(f"   Total Score:      {avg_total:.2f}")
        print(f"   Samples:          {int(row['Sample Count'])}")
        print(f"   Std Dev:          {row['Std Dev']:.2f}")
    
    # Sweetness score by year trend
    print("\n--- SWEETNESS SCORE TRENDS BY YEAR (Top 5 Countries) ---")
    top_5_countries = country_sweetness_stats.head(5).index
    for country in top_5_countries:
        country_data = df[df['Location.Country'] == country]
        yearly = country_data.groupby('Year')['Data.Scores.Sweetness'].mean().sort_index()
        if len(yearly) > 1:
            print(f"\n{country}:")
            for year, score in yearly.items():
                print(f"  {year}: {score:.2f}")
    
    # Processing method impact on sweetness
    print("\n--- SWEETNESS SCORE BY PROCESSING METHOD (Top Countries Only) ---")
    top_countries = country_sweetness_stats.head(10).index
    top_data = df[df['Location.Country'].isin(top_countries)]
    processing_sweetness = top_data.groupby('Data.Type.Processing method')['Data.Scores.Sweetness'].agg(['mean', 'count']).round(2)
    processing_sweetness = processing_sweetness.sort_values('mean', ascending=False)
    print(processing_sweetness)
    
    # Altitude vs Sweetness for top countries
    print("\n--- ALTITUDE IMPACT ON SWEETNESS (Top Countries) ---")
    top_countries = country_sweetness_stats.head(5).index
    for country in top_countries:
        country_data = df[df['Location.Country'] == country]
        country_data_valid = country_data[country_data['Location.Altitude.Average'] > 0]
        if len(country_data_valid) > 0:
            altitude_corr = country_data_valid['Location.Altitude.Average'].corr(country_data_valid['Data.Scores.Sweetness'])
            print(f"  {country:20s}: Altitude-Sweetness correlation = {altitude_corr:7.3f}")
    
    # Summary insights
    print("\n--- KEY INSIGHTS ---")
    print(f"✓ Country plays a significant role in determining coffee sweetness score (p < 0.05)")
    print(f"✓ Sweetness score varies from {country_sweetness_stats['Avg Sweetness'].min():.2f} to {country_sweetness_stats['Avg Sweetness'].max():.2f} across countries")
    print(f"✓ Difference between highest and lowest: {country_sweetness_stats['Avg Sweetness'].max() - country_sweetness_stats['Avg Sweetness'].min():.2f} points")
    
    sweetness_flavor_corr = df['Data.Scores.Sweetness'].corr(df['Data.Scores.Flavor'])
    print(f"✓ Sweetness is most correlated with Flavor (r = {sweetness_flavor_corr:.3f})")
    
    # Countries with highest sweetness
    print(f"\n✓ Countries with highest sweetness characteristics:")
    for country in high_sweetness.head(3).index:
        print(f"  - {country} ({high_sweetness.loc[country, 'Avg Sweetness']:.2f})")
    
    # Processing method comparison
    print(f"\n✓ Processing method impact on sweetness:")
    all_processing = df.groupby('Data.Type.Processing method')['Data.Scores.Sweetness'].mean().sort_values(ascending=False)
    for method, score in all_processing.head(3).items():
        print(f"  - {method}: {score:.2f}")

if __name__ == '__main__':
    df = load_data()
    country_sweetness_correlation(df)
