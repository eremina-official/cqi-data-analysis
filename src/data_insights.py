from helpers import load_data, filter_countries_by_sample_count, print_filtering_summary


def country_quality_analysis(df):
    """Analyze which countries produce the highest-rated coffee on average."""

    print("=" * 80)
    print("COUNTRY COFFEE QUALITY ANALYSIS")
    print("=" * 80)

    # Filter out countries with less than 2 samples
    df, filter_stats = filter_countries_by_sample_count(df)
    print_filtering_summary(filter_stats)

    # Calculate statistics by country
    country_stats = (
        df.groupby("Location.Country")
        .agg(
            {
                "Data.Scores.Total": ["mean", "median", "std", "min", "max", "count"],
                "Data.Scores.Aroma": "mean",
                "Data.Scores.Flavor": "mean",
                "Data.Scores.Acidity": "mean",
                "Data.Scores.Body": "mean",
                "Data.Scores.Balance": "mean",
            }
        )
        .round(2)
    )

    # Flatten column names
    country_stats.columns = [
        "Avg Score",
        "Median Score",
        "Std Dev",
        "Min Score",
        "Max Score",
        "Sample Count",
        "Avg Aroma",
        "Avg Flavor",
        "Avg Acidity",
        "Avg Body",
        "Avg Balance",
    ]

    # Sort by average score descending
    country_stats = country_stats.sort_values("Avg Score", ascending=False)

    print("\n--- TOP 20 COUNTRIES BY AVERAGE COFFEE QUALITY SCORE ---")
    top_20 = country_stats.head(20)[["Avg Score", "Median Score", "Sample Count", "Std Dev"]]
    print(top_20)

    print("\n--- BOTTOM 10 COUNTRIES BY AVERAGE COFFEE QUALITY SCORE ---")
    bottom_10 = country_stats.tail(10)[["Avg Score", "Median Score", "Sample Count", "Std Dev"]]
    print(bottom_10)

    # Quality ranking with detailed metrics
    print("\n--- DETAILED QUALITY ANALYSIS - TOP 10 COUNTRIES ---")
    top_10_detailed = country_stats.head(10)
    for idx, (country, row) in enumerate(top_10_detailed.iterrows(), 1):
        print(f"\n{idx}. {country}")
        print(f"   Average Score:  {row['Avg Score']:.2f}")
        print(f"   Median Score:   {row['Median Score']:.2f}")
        print(f"   Score Range:    {row['Min Score']:.2f} - {row['Max Score']:.2f}")
        print(f"   Sample Count:   {int(row['Sample Count'])}")
        print(f"   Consistency:    {row['Std Dev']:.2f} (std dev)")
        print(f"   Aroma:          {row['Avg Aroma']:.2f}")
        print(f"   Flavor:         {row['Avg Flavor']:.2f}")
        print(f"   Acidity:        {row['Avg Acidity']:.2f}")
        print(f"   Body:           {row['Avg Body']:.2f}")
        print(f"   Balance:        {row['Avg Balance']:.2f}")

    # Quality tiers
    print("\n--- QUALITY TIER CLASSIFICATION ---")
    avg_score = df["Data.Scores.Total"].mean()

    tier_elite = country_stats[country_stats["Avg Score"] >= avg_score + 2]
    tier_premium = country_stats[
        (country_stats["Avg Score"] >= avg_score) & (country_stats["Avg Score"] < avg_score + 2)
    ]
    tier_standard = country_stats[country_stats["Avg Score"] < avg_score]

    print(f"\nGlobal Average Score: {avg_score:.2f}\n")

    print("ELITE TIER (Avg > 85.5):")
    for country in tier_elite.index:
        print(f"  {country:20s}: {tier_elite.loc[country, 'Avg Score']:.2f}")

    print("\nPREMIUM TIER (Avg 83.5-85.5):")
    for country in tier_premium.index:
        print(f"  {country:20s}: {tier_premium.loc[country, 'Avg Score']:.2f}")

    print("\nSTANDARD TIER (Avg < 83.5):")
    for country in tier_standard.index:
        print(f"  {country:20s}: {tier_standard.loc[country, 'Avg Score']:.2f}")

    # Countries with high consistency (low std dev)
    print("\n--- MOST CONSISTENT COUNTRIES (Lowest Variability) ---")
    high_consistency = (
        country_stats[country_stats["Sample Count"] >= 10].sort_values("Std Dev").head(10)
    )
    for country, row in high_consistency.iterrows():
        print(
            f"  {country:20s}: Avg {row['Avg Score']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)"
        )

    # Countries with high variability
    print("\n--- MOST VARIABLE COUNTRIES (Highest Variability) ---")
    low_consistency = (
        country_stats[country_stats["Sample Count"] >= 10]
        .sort_values("Std Dev", ascending=False)
        .head(10)
    )
    for country, row in low_consistency.iterrows():
        print(
            f"  {country:20s}: Avg {row['Avg Score']:.2f}, Std Dev {row['Std Dev']:.2f} ({int(row['Sample Count'])} samples)"
        )

    # Best performers by sample size
    print("\n--- COUNTRIES WITH MOST SAMPLES (Top 10) ---")
    by_samples = country_stats.sort_values("Sample Count", ascending=False).head(10)
    for country, row in by_samples.iterrows():
        print(
            f"  {country:20s}: {int(row['Sample Count']):4d} samples, Avg Score {row['Avg Score']:.2f}"
        )

    # Summary statistics
    print("\n--- SUMMARY STATISTICS ---")
    print(f"Total Countries:           {len(country_stats)}")
    print(
        f"Highest Avg Score:         {country_stats['Avg Score'].max():.2f} ({country_stats['Avg Score'].idxmax()})"
    )
    print(
        f"Lowest Avg Score:          {country_stats['Avg Score'].min():.2f} ({country_stats['Avg Score'].idxmin()})"
    )
    print(f"Global Average:            {df['Data.Scores.Total'].mean():.2f}")
    print(f"Global Median:             {df['Data.Scores.Total'].median():.2f}")
    print(
        f"Score Range:               {df['Data.Scores.Total'].min():.2f} - {df['Data.Scores.Total'].max():.2f}"
    )


if __name__ == "__main__":
    df = load_data()
    country_quality_analysis(df)
