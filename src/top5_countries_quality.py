import pandas as pd
import matplotlib.pyplot as plt
import os
from helpers import load_data, filter_countries_by_sample_count, get_project_root


def create_top5_country_chart(df, output_file=None):
    """Create horizontal bar chart showing top 5 countries by average total score."""

    # Set default output path if not provided
    if output_file is None:
        project_root = get_project_root()
        output_file = os.path.join(project_root, "output", "top5_countries_quality_chart.png")

    # Ensure output directory exists
    output_dir = os.path.dirname(output_file)
    os.makedirs(output_dir, exist_ok=True)

    # Filter out countries with less than 2 samples
    df, filter_stats = filter_countries_by_sample_count(df)

    # Calculate average total score by country and get top 5
    country_scores = (
        df.groupby("Location.Country")["Data.Scores.Total"].mean().sort_values(ascending=False)
    )
    top_5_scores = country_scores.head(5).sort_values(ascending=True)

    # Create figure and axis with larger size
    fig, ax = plt.subplots(figsize=(10, 6))

    # Create horizontal bar chart with gradient colors
    colors = ["#d4a581", "#b68966", "#996e4d", "#7c5435", "#613b1f"]
    bars = ax.barh(
        top_5_scores.index,
        top_5_scores.values,
        color=colors,
        edgecolor="#613b1f",
        linewidth=2.5,
        alpha=0.9,
    )

    # Add value labels on the bars
    for i, (country, score) in enumerate(top_5_scores.items()):
        ax.text(
            score + 2, i, f"{score:.2f}", va="center", fontsize=12, fontweight="bold", color="black"
        )

    # Customize the chart
    ax.set_xlabel("Average Total Score", fontsize=13, fontweight="bold")
    ax.set_ylabel("Country", fontsize=13, fontweight="bold")
    ax.set_title(
        "Top 5 Countries Producing Highest Quality Coffee\n(Average Total Score)",
        fontsize=15,
        fontweight="bold",
        pad=20,
    )

    # Add grid for better readability
    ax.grid(axis="x", alpha=0.3, linestyle="--", linewidth=1)
    ax.set_axisbelow(True)

    # Set x-axis limits
    ax.set_xlim(0, 100)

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
    print("TOP 5 COUNTRIES - DETAILED ANALYSIS")
    print("=" * 70)

    for idx, (country, score) in enumerate(top_5_scores.sort_values(ascending=False).items(), 1):
        country_data = df[df["Location.Country"] == country]
        sample_count = len(country_data)

        avg_aroma = country_data["Data.Scores.Aroma"].mean()
        avg_flavor = country_data["Data.Scores.Flavor"].mean()
        avg_acidity = country_data["Data.Scores.Acidity"].mean()
        avg_body = country_data["Data.Scores.Body"].mean()
        avg_balance = country_data["Data.Scores.Balance"].mean()
        std_dev = country_data["Data.Scores.Total"].std()

        print(f"\n🏆 #{idx}. {country}")
        print(f"   Total Score:      {score:.2f}")
        print(f"   Aroma:            {avg_aroma:.2f}")
        print(f"   Flavor:           {avg_flavor:.2f}")
        print(f"   Acidity:          {avg_acidity:.2f}")
        print(f"   Body:             {avg_body:.2f}")
        print(f"   Balance:          {avg_balance:.2f}")
        print(f"   Samples:          {sample_count}")
        print(f"   Std Dev:          {std_dev:.2f}")

    # Ranking differences
    print("\n" + "=" * 70)
    print("RANKING DIFFERENCES")
    print("=" * 70)

    top_5_list = top_5_scores.sort_values(ascending=False).values
    for i in range(len(top_5_list) - 1):
        diff = top_5_list[i] - top_5_list[i + 1]
        print(f"\nPosition {i+1} to {i+2}: {diff:+.2f} points difference")

    # Gap to next country
    next_country_score = country_scores.iloc[5]
    gap = top_5_scores.min() - next_country_score
    print(f"\nGap from 5th to 6th place: {gap:+.2f} points")


if __name__ == "__main__":
    df = load_data()
    create_top5_country_chart(df)
