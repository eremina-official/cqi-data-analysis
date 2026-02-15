import pandas as pd
from helpers import (
    load_data,
    filter_countries_by_sample_count,
    print_filtering_summary,
    ensure_output_directory,
)


def altitude_quality_analysis(df):
    """Analyze how farm altitude affects coffee quality."""

    print("=" * 80)
    print("ALTITUDE IMPACT ON COFFEE QUALITY ANALYSIS")
    print("=" * 80)

    # Filter out countries with less than 2 samples
    df, filter_stats = filter_countries_by_sample_count(df)
    # df_valid = df[
    #     df["Location.Altitude.Average"].notna()
    # ].copy()  # Only records with valid altitude
    df_valid = df.query("`Location.Altitude.Average` != 0")

    print_filtering_summary(filter_stats)

    print(f"\nDataset Summary:")
    print(f"  Total records: {len(df)}")
    print(f"  Records with valid altitude data: {len(df_valid)}")
    print(f"  Records with missing altitude data: {len(df) - len(df_valid)}")

    if len(df_valid) == 0:
        print("\nNo valid altitude data available for analysis.")
        return

    # Altitude range statistics
    print("\n--- ALTITUDE STATISTICS (meters) ---")
    alt_stats = df_valid["Location.Altitude.Average"].describe()
    print(f"  Minimum:     {alt_stats['min']:.0f} m")
    print(f"  Maximum:     {alt_stats['max']:.0f} m")
    print(f"  Mean:        {alt_stats['mean']:.0f} m")
    print(f"  Median:      {alt_stats['50%']:.0f} m")
    print(f"  Std Dev:     {alt_stats['std']:.0f} m")

    # Define altitude categories
    altitude_bins = [0, 500, 1000, 1200, 1400, 1600, 2000, 3000]
    altitude_labels = [
        "0-500m",
        "500-1000m",
        "1000-1200m",
        "1200-1400m",
        "1400-1600m",
        "1600-2000m",
        "2000m+",
    ]
    df_valid["Altitude_Category"] = pd.cut(
        df_valid["Location.Altitude.Average"], bins=altitude_bins, labels=altitude_labels
    )

    # Quality attributes to analyze
    quality_attrs = [
        "Data.Scores.Aroma",
        "Data.Scores.Flavor",
        "Data.Scores.Aftertaste",
        "Data.Scores.Acidity",
        "Data.Scores.Body",
        "Data.Scores.Balance",
        "Data.Scores.Uniformity",
        "Data.Scores.Sweetness",
        "Data.Scores.Total",
    ]

    # Analyze by altitude category
    print("\n--- AVERAGE QUALITY SCORES BY ALTITUDE CATEGORY ---")
    altitude_quality = df_valid.groupby("Altitude_Category")[quality_attrs].mean().round(2)
    print(altitude_quality)

    # Sample counts by altitude category
    print("\n--- SAMPLE COUNT BY ALTITUDE CATEGORY ---")
    alt_counts = df_valid["Altitude_Category"].value_counts().sort_index()
    for alt_cat, count in alt_counts.items():
        percentage = (count / len(df_valid)) * 100
        print(f"  {alt_cat:15s}: {count:4d} samples ({percentage:5.1f}%)")

    # Correlation analysis
    print("\n--- CORRELATION: ALTITUDE vs QUALITY METRICS ---")
    correlations = (
        df_valid[["Location.Altitude.Average"] + quality_attrs]
        .corr()["Location.Altitude.Average"]
        .sort_values(ascending=False)
    )
    for attr, corr in correlations.items():
        if attr != "Location.Altitude.Average":
            attr_name = attr.replace("Data.Scores.", "")
            direction = "positive" if corr > 0 else "negative"
            strength = "strong" if abs(corr) > 0.5 else "moderate" if abs(corr) > 0.3 else "weak"
            print(f"  {attr_name:15s}: {corr:7.3f} ({strength} {direction})")

    # Best altitude range analysis
    print("\n--- HIGHEST QUALITY BY ALTITUDE RANGE ---")
    best_altitude = altitude_quality["Data.Scores.Total"].idxmax()
    best_score = altitude_quality["Data.Scores.Total"].max()
    print(f"  Best altitude range: {best_altitude} with avg score {best_score:.2f}")

    # Detailed altitude ranges
    print("\n--- DETAILED ANALYSIS BY ALTITUDE RANGE ---")
    for alt_cat in altitude_labels:
        alt_data = df_valid[df_valid["Altitude_Category"] == alt_cat]
        if len(alt_data) > 0:
            print(f"\n{alt_cat}:")
            print(f"  Sample count:        {len(alt_data)}")
            print(f"  Avg total score:     {alt_data['Data.Scores.Total'].mean():.2f}")
            print(f"  Avg aroma:           {alt_data['Data.Scores.Aroma'].mean():.2f}")
            print(f"  Avg flavor:          {alt_data['Data.Scores.Flavor'].mean():.2f}")
            print(f"  Avg acidity:         {alt_data['Data.Scores.Acidity'].mean():.2f}")
            print(f"  Avg body:            {alt_data['Data.Scores.Body'].mean():.2f}")
            print(f"  Avg balance:         {alt_data['Data.Scores.Balance'].mean():.2f}")
            print(f"  Std dev (quality):   {alt_data['Data.Scores.Total'].std():.2f}")

    # High altitude (>1200m) vs Low altitude (<1000m)
    print("\n--- HIGH ALTITUDE (>1200m) vs LOW ALTITUDE (<1000m) COMPARISON ---")
    high_alt = df_valid[df_valid["Location.Altitude.Average"] > 1200]
    low_alt = df_valid[df_valid["Location.Altitude.Average"] < 1000]

    if len(high_alt) > 0 and len(low_alt) > 0:
        print(f"\nHigh Altitude (>1200m): {len(high_alt)} samples")
        print(f"  Avg total score:     {high_alt['Data.Scores.Total'].mean():.2f}")
        print(f"  Avg aroma:           {high_alt['Data.Scores.Aroma'].mean():.2f}")
        print(f"  Avg flavor:          {high_alt['Data.Scores.Flavor'].mean():.2f}")
        print(f"  Avg acidity:         {high_alt['Data.Scores.Acidity'].mean():.2f}")

        print(f"\nLow Altitude (<1000m): {len(low_alt)} samples")
        print(f"  Avg total score:     {low_alt['Data.Scores.Total'].mean():.2f}")
        print(f"  Avg aroma:           {low_alt['Data.Scores.Aroma'].mean():.2f}")
        print(f"  Avg flavor:          {low_alt['Data.Scores.Flavor'].mean():.2f}")
        print(f"  Avg acidity:         {low_alt['Data.Scores.Acidity'].mean():.2f}")

        diff = high_alt["Data.Scores.Total"].mean() - low_alt["Data.Scores.Total"].mean()
        print(
            f"\nDifference: {diff:+.2f} (High altitude coffees are {abs(diff):.2f} points higher)"
        )

    # Top countries by altitude
    print("\n--- AVERAGE ALTITUDE BY COUNTRY (Top 15) ---")
    country_alt = (
        df_valid.groupby("Location.Country")
        .agg(
            {
                "Location.Altitude.Average": ["mean", "min", "max", "count"],
                "Data.Scores.Total": "mean",
            }
        )
        .round(2)
    )
    country_alt.columns = ["Avg Alt", "Min Alt", "Max Alt", "Count", "Avg Score"]
    country_alt = country_alt.sort_values("Avg Alt", ascending=False).head(15)
    print(country_alt)

    # Countries with high quality at different altitudes
    print("\n--- HIGH-ALTITUDE SPECIALIST COUNTRIES (Avg Alt >1200m) ---")
    high_alt_countries = (
        df_valid[df_valid["Location.Altitude.Average"] > 1200]
        .groupby("Location.Country")
        .agg({"Data.Scores.Total": ["mean", "count"], "Location.Altitude.Average": "mean"})
        .round(2)
    )
    high_alt_countries.columns = ["Avg Score", "Count", "Avg Altitude"]
    high_alt_countries = (
        high_alt_countries[high_alt_countries["Count"] >= 5]
        .sort_values("Avg Score", ascending=False)
        .head(10)
    )
    print(high_alt_countries)

    # Regression insight
    print("\n--- KEY INSIGHTS ---")
    correlation = df_valid["Location.Altitude.Average"].corr(df_valid["Data.Scores.Total"])
    print(f"Altitude-Quality correlation coefficient: {correlation:.3f}")

    if correlation > 0.3:
        print("✓ Strong positive correlation: Higher altitude farms produce better quality coffee")
    elif correlation > 0.1:
        print("✓ Moderate positive correlation: Higher altitude tends to improve quality slightly")
    elif correlation > -0.1:
        print("✓ Weak relationship: Altitude has minimal impact on quality")
    elif correlation > -0.3:
        print("✓ Moderate negative correlation: Lower altitude produces slightly better quality")
    else:
        print("✓ Strong negative correlation: Lower altitude farms produce better quality coffee")


if __name__ == "__main__":
    df = load_data()
    altitude_quality_analysis(df)
