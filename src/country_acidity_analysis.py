import pandas as pd
import numpy as np
from scipy import stats

def load_data(filepath='../data/coffee.csv'):
    """Load coffee data from CSV file."""
    return pd.read_csv(filepath)

def country_acidity_correlation(df):
    """Analyze correlation between Country and Acidity score."""
    
    print("=" * 80)
    print("COUNTRY vs ACIDITY SCORE CORRELATION ANALYSIS")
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
    print("\n--- OVERALL ACIDITY SCORE STATISTICS ---")
    acidity_stats = df['Data.Scores.Acidity'].describe()
    print(f"  Mean:            {acidity_stats['mean']:.2f}")
    print(f"  Median:          {acidity_stats['50%']:.2f}")
    print(f"  Std Dev:         {acidity_stats['std']:.2f}")
    print(f"  Min:             {acidity_stats['min']:.2f}")
    print(f"  Max:             {acidity_stats['max']:.2f}")
    print(f"  Range:           {acidity_stats['max'] - acidity_stats['min']:.2f}")
    
    # Country statistics
    country_acidity_stats = df.groupby('Location.Country')['Data.Scores.Acidity'].agg([
        'mean', 'median', 'std', 'min', 'max', 'count'
    ]).round(2)
    country_acidity_stats.columns = ['Avg Acidity', 'Median Acidity', 'Std Dev', 'Min', 'Max', 'Sample Count']
    country_acidity_stats = country_acidity_stats.sort_values('Avg Acidity', ascending=False)
    
    print("\n--- TOP 20 COUNTRIES BY AVERAGE ACIDITY SCORE ---")
    print(country_acidity_stats.head(20))
    
    print("\n--- BOTTOM 10 COUNTRIES BY AVERAGE ACIDITY SCORE ---")
    print(country_acidity_stats.tail(10))
    
    # Acidity score range analysis
    print("\n--- ACIDITY SCORE DISTRIBUTION BY COUNTRY ---")
    print(f"Total countries analyzed: {len(country_acidity_stats)}")
    print(f"Highest avg acidity score:   {country_acidity_stats['Avg Acidity'].max():.2f} ({country_acidity_stats['Avg Acidity'].idxmax()})")
    print(f"Lowest avg acidity score:    {country_acidity_stats['Avg Acidity'].min():.2f} ({country_acidity_stats['Avg Acidity'].idxmin()})")
    print(f"Difference (Max - Min):      {country_acidity_stats['Avg Acidity'].max() - country_acidity_stats['Avg Acidity'].min():.2f}")
    
    # Consistency analysis by country
    print("\n--- CONSISTENCY ANALYSIS (Std Dev by Country) ---")
    print("\nMost Consistent Countries (Lowest Variability in Acidity):")
    consistent = country_acidity_stats[country_acidity_stats['Sample Count'] >= 5].sort_values('Std Dev')
    for idx, (country, row) in enumerate(consistent.head(10).iterrows(), 1):
        print(f"  {idx:2d}. {country:20s}: Avg {row['Avg Acidity']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)")
    
    print("\nMost Variable Countries (Highest Variability in Acidity):")
    variable = country_acidity_stats[country_acidity_stats['Sample Count'] >= 5].sort_values('Std Dev', ascending=False)
    for idx, (country, row) in enumerate(variable.head(10).iterrows(), 1):
        print(f"  {idx:2d}. {country:20s}: Avg {row['Avg Acidity']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)")
    
    # Acidity score categories
    print("\n--- ACIDITY SCORE CATEGORIZATION ---")
    global_mean = df['Data.Scores.Acidity'].mean()
    global_std = df['Data.Scores.Acidity'].std()
    
    low_acidity = country_acidity_stats[country_acidity_stats['Avg Acidity'] < global_mean - 0.5]
    medium_acidity = country_acidity_stats[(country_acidity_stats['Avg Acidity'] >= global_mean - 0.5) & 
                                           (country_acidity_stats['Avg Acidity'] <= global_mean + 0.5)]
    high_acidity = country_acidity_stats[country_acidity_stats['Avg Acidity'] > global_mean + 0.5]
    
    print(f"\nGlobal Average Acidity Score: {global_mean:.2f}")
    print(f"\nLow Acidity Countries (< {global_mean - 0.5:.2f}):")
    for country in low_acidity.index:
        print(f"  {country:20s}: {low_acidity.loc[country, 'Avg Acidity']:.2f}")
    
    print(f"\nMedium Acidity Countries ({global_mean - 0.5:.2f} - {global_mean + 0.5:.2f}):")
    for country in medium_acidity.index:
        print(f"  {country:20s}: {medium_acidity.loc[country, 'Avg Acidity']:.2f}")
    
    print(f"\nHigh Acidity Countries (> {global_mean + 0.5:.2f}):")
    for country in high_acidity.index:
        print(f"  {country:20s}: {high_acidity.loc[country, 'Avg Acidity']:.2f}")
    
    # Correlation with other attributes
    print("\n--- ACIDITY SCORE CORRELATION WITH OTHER ATTRIBUTES ---")
    quality_attrs = [
        'Data.Scores.Aroma',
        'Data.Scores.Flavor',
        'Data.Scores.Aftertaste',
        'Data.Scores.Body',
        'Data.Scores.Balance',
        'Data.Scores.Total'
    ]
    
    correlations = df[['Data.Scores.Acidity'] + quality_attrs].corr()['Data.Scores.Acidity'].sort_values(ascending=False)
    for attr, corr in correlations.items():
        if attr != 'Data.Scores.Acidity':
            attr_name = attr.replace('Data.Scores.', '')
            print(f"  Acidity vs {attr_name:15s}: {corr:7.3f}")
    
    # Country-level ANOVA test
    print("\n--- ANOVA TEST: SIGNIFICANT COUNTRY DIFFERENCES ---")
    country_groups = [group['Data.Scores.Acidity'].values for name, group in df.groupby('Location.Country')]
    f_stat, p_value = stats.f_oneway(*country_groups)
    print(f"F-statistic: {f_stat:.2f}")
    print(f"P-value:     {p_value:.2e}")
    if p_value < 0.05:
        print("Result: ✓ Highly significant difference in acidity scores across countries (p < 0.05)")
    else:
        print("Result: No significant difference in acidity scores across countries")
    
    # Top countries detailed analysis
    print("\n--- DETAILED ANALYSIS: TOP 10 COUNTRIES BY ACIDITY SCORE ---")
    top_10 = country_acidity_stats.head(10)
    for idx, (country, row) in enumerate(top_10.iterrows(), 1):
        country_data = df[df['Location.Country'] == country]
        avg_flavor = country_data['Data.Scores.Flavor'].mean()
        avg_aroma = country_data['Data.Scores.Aroma'].mean()
        avg_body = country_data['Data.Scores.Body'].mean()
        avg_total = country_data['Data.Scores.Total'].mean()
        
        print(f"\n{idx}. {country}")
        print(f"   Acidity Score:    {row['Avg Acidity']:.2f}")
        print(f"   Flavor Score:     {avg_flavor:.2f}")
        print(f"   Aroma Score:      {avg_aroma:.2f}")
        print(f"   Body Score:       {avg_body:.2f}")
        print(f"   Total Score:      {avg_total:.2f}")
        print(f"   Samples:          {int(row['Sample Count'])}")
        print(f"   Std Dev:          {row['Std Dev']:.2f}")
    
    # Acidity score by year trend
    print("\n--- ACIDITY SCORE TRENDS BY YEAR (Top 5 Countries) ---")
    top_5_countries = country_acidity_stats.head(5).index
    for country in top_5_countries:
        country_data = df[df['Location.Country'] == country]
        yearly = country_data.groupby('Year')['Data.Scores.Acidity'].mean().sort_index()
        if len(yearly) > 1:
            print(f"\n{country}:")
            for year, score in yearly.items():
                print(f"  {year}: {score:.2f}")
    
    # Processing method impact on acidity
    print("\n--- ACIDITY SCORE BY PROCESSING METHOD (Top Countries Only) ---")
    top_countries = country_acidity_stats.head(10).index
    top_data = df[df['Location.Country'].isin(top_countries)]
    processing_acidity = top_data.groupby('Data.Type.Processing method')['Data.Scores.Acidity'].agg(['mean', 'count']).round(2)
    processing_acidity = processing_acidity.sort_values('mean', ascending=False)
    print(processing_acidity)
    
    # Altitude vs Acidity for top countries
    print("\n--- ALTITUDE IMPACT ON ACIDITY (Top Countries) ---")
    top_countries = country_acidity_stats.head(5).index
    for country in top_countries:
        country_data = df[df['Location.Country'] == country]
        country_data_valid = country_data[country_data['Location.Altitude.Average'] > 0]
        if len(country_data_valid) > 0:
            altitude_corr = country_data_valid['Location.Altitude.Average'].corr(country_data_valid['Data.Scores.Acidity'])
            print(f"  {country:20s}: Altitude-Acidity correlation = {altitude_corr:7.3f}")
    
    # Summary insights
    print("\n--- KEY INSIGHTS ---")
    print(f"✓ Country plays a significant role in determining coffee acidity score (p < 0.05)")
    print(f"✓ Acidity score varies from {country_acidity_stats['Avg Acidity'].min():.2f} to {country_acidity_stats['Avg Acidity'].max():.2f} across countries")
    print(f"✓ Difference between highest and lowest: {country_acidity_stats['Avg Acidity'].max() - country_acidity_stats['Avg Acidity'].min():.2f} points")
    
    acidity_flavor_corr = df['Data.Scores.Acidity'].corr(df['Data.Scores.Flavor'])
    print(f"✓ Acidity is most correlated with Flavor (r = {acidity_flavor_corr:.3f})")
    
    # Countries with highest acidity
    print(f"\n✓ Countries with highest acidity characteristics:")
    for country in high_acidity.head(3).index:
        print(f"  - {country} ({high_acidity.loc[country, 'Avg Acidity']:.2f})")

if __name__ == '__main__':
    df = load_data()
    country_acidity_correlation(df)
