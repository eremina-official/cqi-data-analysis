import pandas as pd
import matplotlib.pyplot as plt
import os
from helpers import load_data, filter_countries_by_sample_count, get_project_root

def create_country_quality_chart(df, output_file=None):
    """Create horizontal bar chart showing average total score by country."""
    
    # Set default output path if not provided
    if output_file is None:
        project_root = get_project_root()
        output_file = os.path.join(project_root, 'output', 'country_quality_chart.png')
    
    # Ensure output directory exists
    output_dir = os.path.dirname(output_file)
    os.makedirs(output_dir, exist_ok=True)
    
    # Filter out countries with less than 2 samples
    df, filter_stats = filter_countries_by_sample_count(df)
    # Calculate average total score by country
    country_scores = df.groupby('Location.Country')['Data.Scores.Total'].mean().sort_values(ascending=True)
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(12, 10))
    
    # Create horizontal bar chart
    bars = ax.barh(country_scores.index, country_scores.values, color='steelblue', edgecolor='navy', alpha=0.8)
    
    # Add value labels on the bars
    for i, (country, score) in enumerate(country_scores.items()):
        ax.text(score + 0.1, i, f'{score:.2f}', va='center', fontsize=9)
    
    # Customize the chart
    ax.set_xlabel('Average Total Score', fontsize=12, fontweight='bold')
    ax.set_ylabel('Country', fontsize=12, fontweight='bold')
    ax.set_title('Coffee Quality by Country\n(Average Total Score)', fontsize=14, fontweight='bold', pad=20)
    
    # Add grid for better readability
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    # Set x-axis limits
    ax.set_xlim(0, country_scores.max() + 2)
    
    # Color code bars based on score ranges
    for i, bar in enumerate(bars):
        score = country_scores.values[i]
        if score >= 85:
            bar.set_color('darkgreen')
            bar.set_alpha(0.8)
        elif score >= 83.5:
            bar.set_color('steelblue')
            bar.set_alpha(0.8)
        else:
            bar.set_color('orange')
            bar.set_alpha(0.8)
    
    # Tight layout
    plt.tight_layout()
    
    # Save the chart
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✓ Chart saved as '{output_file}'")
    
    # Display the chart
    plt.show()
    
    # Print summary statistics
    print("\n" + "=" * 60)
    print("COUNTRY QUALITY SCORE SUMMARY")
    print("=" * 60)
    print(f"\nTotal countries analyzed: {len(country_scores)}")
    print(f"Highest average score:   {country_scores.max():.2f} ({country_scores.idxmax()})")
    print(f"Lowest average score:    {country_scores.min():.2f} ({country_scores.idxmin()})")
    print(f"Global average:          {country_scores.mean():.2f}")
    print(f"Median score:            {country_scores.median():.2f}")
    
    print("\n--- TOP 10 COUNTRIES ---")
    for idx, (country, score) in enumerate(country_scores.nlargest(10).items(), 1):
        print(f"{idx:2d}. {country:20s}: {score:.2f}")
    
    print("\n--- QUALITY TIER ---")
    elite = country_scores[country_scores >= 85]
    premium = country_scores[(country_scores >= 83.5) & (country_scores < 85)]
    standard = country_scores[country_scores < 83.5]
    
    print(f"\n🟢 Elite (≥ 85.00):       {len(elite)} countries")
    print(f"🔵 Premium (83.5-84.99): {len(premium)} countries")
    print(f"🟠 Standard (< 83.5):    {len(standard)} countries")

if __name__ == '__main__':
    df = load_data()
    create_country_quality_chart(df)
