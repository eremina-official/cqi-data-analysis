import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from helpers import load_data, get_project_root


def plot_three_coffees_radar(df, output_file=None):
    """
    Create a radar chart comparing flavor attributes for three coffees:
    - Best coffee (highest total score)
    - Middle coffee (median total score)
    - lowest coffee (lowest total score)

    Args:
        df (pd.DataFrame): Coffee dataset
        output_file (str): Output file path. If None, uses default.

    Returns:
        dict: Dictionary containing data for all three coffees
    """
    # Set default output path if not provided
    if output_file is None:
        project_root = get_project_root()
        output_file = os.path.join(project_root, "output", "coffee_quality_comparison.png")

    # Ensure output directory exists
    output_dir = os.path.dirname(output_file)
    os.makedirs(output_dir, exist_ok=True)

    # Find coffees with best, middle, and lowest scores
    # Filter out coffees with 0 values in quality attributes
    attributes = [
        "Data.Scores.Aroma",
        "Data.Scores.Flavor",
        "Data.Scores.Aftertaste",
        "Data.Scores.Acidity",
        "Data.Scores.Body",
        "Data.Scores.Balance",
    ]

    # Only consider coffees with non-zero values for all attributes
    df_valid = df[(df[attributes] > 0).all(axis=1)].copy()

    best_coffee_idx = df_valid["Data.Scores.Total"].idxmax()
    worst_coffee_idx = df_valid["Data.Scores.Total"].idxmin()

    sorted_df = df_valid.sort_values("Data.Scores.Total")
    middle_coffee_idx = sorted_df.iloc[len(sorted_df) // 2].name

    best_coffee = df_valid.loc[best_coffee_idx]
    middle_coffee = df_valid.loc[middle_coffee_idx]
    worst_coffee = df_valid.loc[worst_coffee_idx]

    # Define attributes
    attribute_labels = ["Aroma", "Flavor", "Aftertaste", "Acidity", "Body", "Balance"]

    # Extract values for all three coffees
    best_values = [best_coffee[attr] for attr in attributes]
    middle_values = [middle_coffee[attr] for attr in attributes]
    worst_values = [worst_coffee[attr] for attr in attributes]

    # Number of variables
    num_vars = len(attributes)

    # Compute angle for each axis
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    angles += angles[:1]  # Complete the circle

    # Complete the values lists to close the polygons
    best_values_plot = best_values + best_values[:1]
    middle_values_plot = middle_values + middle_values[:1]
    worst_values_plot = worst_values + worst_values[:1]

    # Create figure and axis with polar projection
    fig, ax = plt.subplots(figsize=(12, 12), subplot_kw=dict(projection="polar"))

    # Plot data for all three coffees
    ax.plot(
        angles, best_values_plot, "o-", linewidth=2.5, color="#27AE60", label="Best Total Score"
    )
    ax.fill(angles, best_values_plot, alpha=0.15, color="#27AE60")

    ax.plot(
        angles,
        middle_values_plot,
        "s-",
        linewidth=2.5,
        color="#F39C12",
        label="Middle Total Score",
    )
    ax.fill(angles, middle_values_plot, alpha=0.15, color="#F39C12")

    ax.plot(
        angles, worst_values_plot, "^-", linewidth=2.5, color="#E74C3C", label="Lowest Total Score"
    )
    ax.fill(angles, worst_values_plot, alpha=0.15, color="#E74C3C")

    # Set labels
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(attribute_labels, size=12, weight="bold")

    # Set y-axis limits and labels
    ax.set_ylim(0, 10)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(["2", "4", "6", "8", "10"], size=10)

    # Grid settings
    ax.grid(True, linestyle="--", alpha=0.7, linewidth=1)

    # Title
    title_text = "Coffee Quality Comparison By Total Score\n(Best vs Middle vs Lowest)"

    ax.set_title(title_text, size=14, weight="bold", pad=30)

    # Legend
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1), fontsize=12)

    # Tight layout
    plt.tight_layout()

    # Save the plot
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    print(f"\n✓ Radar chart saved as '{output_file}'")

    # Display the plot
    plt.show()

    # Print detailed information
    print("\n" + "=" * 80)
    print("COFFEE QUALITY COMPARISON: BEST vs MIDDLE vs lowest")
    print("=" * 80)

    coffees_info = [
        ("BEST COFFEE", best_coffee, best_values, "#27AE60"),
        ("MIDDLE COFFEE", middle_coffee, middle_values, "#F39C12"),
        ("lowest COFFEE", worst_coffee, worst_values, "#E74C3C"),
    ]

    for title, coffee, values, color in coffees_info:
        print(f"\n{title}")
        print("-" * 80)
        print(f"Location:         {coffee['Location.Country']} - {coffee['Location.Region']}")
        print(f"Total Score:      {coffee['Data.Scores.Total']:.2f}/100")

        variety = coffee["Data.Type.Variety"]
        if pd.notna(variety) and variety != "nan":
            print(f"Variety:          {variety}")

        processing = coffee["Data.Type.Processing method"]
        if pd.notna(processing) and processing != "nan":
            print(f"Processing:       {processing}")

        print(f"\nFlavor Attributes:")
        print("-" * 80)
        for label, value in zip(attribute_labels, values):
            bar_length = int(value * 2)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            print(f"  {label:12s}: {value:5.2f}  [{bar}]")

    # Comparison statistics
    print("\n" + "=" * 80)
    print("COMPARISON STATISTICS")
    print("=" * 80)

    best_avg = np.mean(best_values)
    middle_avg = np.mean(middle_values)
    worst_avg = np.mean(worst_values)

    print(f"\nAverage Attribute Score:")
    print(f"  Best Coffee:       {best_avg:.2f}")
    print(f"  Middle Coffee:     {middle_avg:.2f}")
    print(f"  lowest Coffee:      {worst_avg:.2f}")

    print(f"\nDifference (Best - lowest): {best_avg - worst_avg:.2f} points")
    print(f"Difference (Best - Middle): {best_avg - middle_avg:.2f} points")

    # Individual attribute differences
    print(f"\nAttribute Differences (Best vs lowest):")
    print("-" * 80)
    for label, best_val, worst_val in zip(attribute_labels, best_values, worst_values):
        diff = best_val - worst_val
        print(f"  {label:12s}: {best_val:.2f} - {worst_val:.2f} = {diff:+.2f}")

    print("\n" + "=" * 80)

    # Return data
    return {
        "best": {
            "country": best_coffee["Location.Country"],
            "region": best_coffee["Location.Region"],
            "total_score": best_coffee["Data.Scores.Total"],
            "attributes": {label: value for label, value in zip(attribute_labels, best_values)},
        },
        "middle": {
            "country": middle_coffee["Location.Country"],
            "region": middle_coffee["Location.Region"],
            "total_score": middle_coffee["Data.Scores.Total"],
            "attributes": {label: value for label, value in zip(attribute_labels, middle_values)},
        },
        "lowest": {
            "country": worst_coffee["Location.Country"],
            "region": worst_coffee["Location.Region"],
            "total_score": worst_coffee["Data.Scores.Total"],
            "attributes": {label: value for label, value in zip(attribute_labels, worst_values)},
        },
    }


if __name__ == "__main__":
    df = load_data()
    comparison_data = plot_three_coffees_radar(df)
