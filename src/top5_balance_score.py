import pandas as pd
import matplotlib.pyplot as plt
import os
from helpers import load_data, filter_countries_by_sample_count, get_project_root


def create_top5_balance_score_chart(df, output_file=None):
    """
    Create horizontal bar chart showing top 5 countries by average balance score.

    Args:
        df (pd.DataFrame): Coffee dataset
        output_file (str): Output file path. If None, uses default.
    """
    # Set default output path if not provided
    if output_file is None:
        project_root = get_project_root()
        output_file = os.path.join(
            project_root, "output", "top5_countries_balance_score.png"
        )

    # Ensure output directory exists
    output_dir = os.path.dirname(output_file)
    os.makedirs(output_dir, exist_ok=True)

    # Filter out countries with less than 2 samples
    df, filter_stats = filter_countries_by_sample_count(df)

    # Calculate average balance score by country and get top 5
    country_balance = (
        df.groupby("Location.Country")["Data.Scores.Balance"]
        .mean()
        .sort_values(ascending=False)
    )
    top_5_balance = country_balance.head(5).sort_values(ascending=True)

    # Create figure and axis with larger size
    fig, ax = plt.subplots(figsize=(10, 6))

    # Create horizontal bar chart with gradient colors
    colors = ["#2ecc71", "#27ae60", "#229954", "#1e8449", "#186a3b"]
    bars = ax.barh(
        top_5_balance.index,
        top_5_balance.values,
        color=colors,
        edgecolor="darkgreen",
        linewidth=2.5,
        alpha=0.9,
    )

    # Add value labels on the bars
    for i, (country, score) in enumerate(top_5_balance.items()):
        ax.text(
            score - 0.15,
            i,
            f"{score:.2f}",
            va="center",
            fontsize=12,
            fontweight="bold",
            color="white",
        )

    # Customize the chart
    ax.set_xlabel("Average Balance Score", fontsize=13, fontweight="bold")
    ax.set_ylabel("Country", fontsize=13, fontweight="bold")
    ax.set_title(
        "Top 5 Countries by Average Balance Score",
        fontsize=15,
        fontweight="bold",
        pad=20,
    )

    # Add grid for better readability
    ax.grid(axis="x", alpha=0.3, linestyle="--", linewidth=1)
    ax.set_axisbelow(True)

    # Set x-axis limits
    ax.set_xlim(0, 10)

    # Customize tick labels
    ax.tick_params(axis="both", which="major", labelsize=11)

    # Tight layout
    plt.tight_layout()

    # Save the chart
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    print(f"✓ Chart saved as '{output_file}'")

    # Display the chart
    plt.show()

    # Print detailed summary
    print("\n" + "=" * 70)
    print("TOP 5 COUNTRIES - BALANCE SCORE ANALYSIS")
    print("=" * 70)

    for idx, (country, score) in enumerate(top_5_balance.sort_values(ascending=False).items(), 1):
        country_data = df[df["Location.Country"] == country]
        sample_count = len(country_data)

        avg_aroma = country_data["Data.Scores.Aroma"].mean()
        avg_flavor = country_data["Data.Scores.Flavor"].mean()
        avg_aftertaste = country_data["Data.Scores.Aftertaste"].mean()
        avg_acidity = country_data["Data.Scores.Acidity"].mean()
        avg_body = country_data["Data.Scores.Body"].mean()
        avg_total = country_data["Data.Scores.Total"].mean()

        print(f"\n{idx}. {country}")
        print(f"   Balance Score:    {score:.2f}")
        print(f"   Total Score:      {avg_total:.2f}")
        print(f"   Aroma:            {avg_aroma:.2f}")
        print(f"   Flavor:           {avg_flavor:.2f}")
        print(f"   Aftertaste:       {avg_aftertaste:.2f}")
        print(f"   Acidity:          {avg_acidity:.2f}")
        print(f"   Body:             {avg_body:.2f}")
        print(f"   Samples:          {sample_count}")

    # Balance score statistics
    print("\n" + "=" * 70)
    print("BALANCE SCORE STATISTICS")
    print("=" * 70)
    print(f"\nGlobal Statistics:")
    print(f"  Average:          {df['Data.Scores.Balance'].mean():.2f}")
    print(f"  Median:           {df['Data.Scores.Balance'].median():.2f}")
    print(f"  Std Dev:          {df['Data.Scores.Balance'].std():.2f}")
    print(f"  Min:              {df['Data.Scores.Balance'].min():.2f}")
    print(f"  Max:              {df['Data.Scores.Balance'].max():.2f}")

    print(f"\nTop 5 Countries:")
    print(f"  Highest:          {top_5_balance.max():.2f} ({top_5_balance.idxmax()})")
    print(f"  5th Place:        {top_5_balance.min():.2f} ({top_5_balance.idxmin()})")
    print(f"  Difference:       {top_5_balance.max() - top_5_balance.min():.2f} points")


if __name__ == "__main__":
    df = load_data()
    create_top5_balance_score_chart(df)
