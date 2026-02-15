from helpers import (
    load_data,
    filter_countries_by_sample_count,
    print_filtering_summary,
    get_quality_attributes,
)


def basic_analysis(df):
    """Perform basic data analysis on coffee dataset."""

    print("=" * 70)
    print("COFFEE DATA ANALYSIS")
    print("=" * 70)

    # Dataset shape
    print(f"\nDataset Shape: {df.shape[0]} rows, {df.shape[1]} columns")

    # Key statistics
    print("\n--- KEY STATISTICS ---")
    print(f"Countries: {df['Location.Country'].nunique()}")
    print(f"Years covered: {df['Year'].min()} - {df['Year'].max()}")
    print(f"Varieties: {df['Data.Type.Variety'].nunique()}")
    print(f"Samples: {len(df)}")
    print(
        f"""Characteristics: Aroma, Flavor, Aftertaste,
                 Acidity, Body, Balance,
                 Uniformity, Sweetness, Total Score
    """
    )
    print(f"Species types: {df['Data.Type.Species'].nunique()}")

    # Missing data
    print("\n--- MISSING DATA SUMMARY ---")
    missing = df.isnull().sum()
    missing_data = missing[missing > 0].sort_values(ascending=False)
    if len(missing_data) > 0:
        print(missing_data)
    else:
        print("No missing values found!")

    # Top countries
    print("\n--- TOP 10 COUNTRIES BY SAMPLE COUNT ---")
    print(df["Location.Country"].value_counts().head(10))

    # Top rated coffees
    print("\n--- TOP 5 HIGHEST RATED COFFEES ---")
    top_rated = df.nlargest(5, "Data.Scores.Total")[
        ["Location.Country", "Location.Region", "Data.Type.Variety", "Data.Scores.Total"]
    ]
    print(top_rated.to_string(index=False))

    # Quality score breakdown
    print("\n--- QUALITY SCORE COMPONENTS (AVERAGES) ---")
    quality_metrics = {
        "Aroma": df["Data.Scores.Aroma"].mean(),
        "Flavor": df["Data.Scores.Flavor"].mean(),
        "Aftertaste": df["Data.Scores.Aftertaste"].mean(),
        "Acidity": df["Data.Scores.Acidity"].mean(),
        "Body": df["Data.Scores.Body"].mean(),
        "Balance": df["Data.Scores.Balance"].mean(),
        "Uniformity": df["Data.Scores.Uniformity"].mean(),
        "Sweetness": df["Data.Scores.Sweetness"].mean(),
        "Moisture": df["Data.Scores.Moisture"].mean(),
    }
    for metric, value in quality_metrics.items():
        print(f"  {metric:15s}: {value:.2f}")

    # Average scores by country
    print("\n--- AVERAGE TOTAL SCORE BY TOP 10 COUNTRIES ---")
    avg_by_country = (
        df.groupby("Location.Country")["Data.Scores.Total"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )
    print(avg_by_country.round(2))


if __name__ == "__main__":
    df = load_data()
    basic_analysis(df)
