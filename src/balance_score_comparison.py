import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from helpers import load_data, get_project_root


def plot_balance_score_comparison(df, output_file=None):
    """
    Create a radar chart comparing attributes for three coffees based on balance score:
    - Highest balance score
    - Middle balance score
    - Lowest balance score

    Attributes compared: Aroma, Flavor, Aftertaste, Acidity, Body, Total Score

    Args:
        df (pd.DataFrame): Coffee dataset
        output_file (str): Output file path. If None, uses default.

    Returns:
        dict: Dictionary containing data for all three coffees
    """
    # Set default output path if not provided
    if output_file is None:
        project_root = get_project_root()
        output_file = os.path.join(
            project_root, "output", "balance_score_comparison_radar.png"
        )

    # Ensure output directory exists
    output_dir = os.path.dirname(output_file)
    os.makedirs(output_dir, exist_ok=True)

    # Define attributes
    attributes = [
        "Data.Scores.Aroma",
        "Data.Scores.Flavor",
        "Data.Scores.Aftertaste",
        "Data.Scores.Acidity",
        "Data.Scores.Body",
        "Data.Scores.Total",
    ]

    attribute_labels = ["Aroma", "Flavor", "Aftertaste", "Acidity", "Body", "Total Score"]

    # Filter out coffees with zero values in quality attributes
    df_valid = df[(df[attributes] > 0).all(axis=1)].copy()

    # Find coffees with highest, middle, and lowest balance scores
    sorted_df = df_valid.sort_values("Data.Scores.Balance")

    highest_balance_idx = df_valid["Data.Scores.Balance"].idxmax()
    lowest_balance_idx = df_valid["Data.Scores.Balance"].idxmin()
    middle_balance_idx = sorted_df.iloc[len(sorted_df) // 2].name

    highest_balance_coffee = df_valid.loc[highest_balance_idx]
    middle_balance_coffee = df_valid.loc[middle_balance_idx]
    lowest_balance_coffee = df_valid.loc[lowest_balance_idx]

    # Extract values for all three coffees
    highest_values = [highest_balance_coffee[attr] for attr in attributes]
    middle_values = [middle_balance_coffee[attr] for attr in attributes]
    lowest_values = [lowest_balance_coffee[attr] for attr in attributes]

    # Number of variables
    num_vars = len(attributes)

    # Compute angle for each axis
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    angles += angles[:1]  # Complete the circle

    # Complete the values lists to close the polygons
    highest_values_plot = highest_values + highest_values[:1]
    middle_values_plot = middle_values + middle_values[:1]
    lowest_values_plot = lowest_values + lowest_values[:1]

    # Create figure and axis with polar projection
    fig, ax = plt.subplots(figsize=(12, 12), subplot_kw=dict(projection="polar"))

    # Plot data for all three coffees
    ax.plot(
        angles,
        highest_values_plot,
        "o-",
        linewidth=2.5,
        color="#27AE60",
        label="Highest Balance",
    )
    ax.fill(angles, highest_values_plot, alpha=0.15, color="#27AE60")

    ax.plot(
        angles,
        middle_values_plot,
        "s-",
        linewidth=2.5,
        color="#F39C12",
        label="Middle Balance",
    )
    ax.fill(angles, middle_values_plot, alpha=0.15, color="#F39C12")

    ax.plot(
        angles,
        lowest_values_plot,
        "^-",
        linewidth=2.5,
        color="#E74C3C",
        label="Lowest Balance",
    )
    ax.fill(angles, lowest_values_plot, alpha=0.15, color="#E74C3C")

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
    title_text = "Coffee Comparison by Balance Score\n"
    title_text += "Attributes: Aroma, Flavor, Aftertaste, Acidity, Body, Total Score"

    ax.set_title(title_text, size=14, weight="bold", pad=30)

    # Legend
    ax.legend(loc="upper right", bbox_to_anchor=(1.3, 1.1), fontsize=11)

    # Tight layout
    plt.tight_layout()

    # Save the plot
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    print(f"\n✓ Radar chart saved as '{output_file}'")

    # Display the plot
    plt.show()

    # Print detailed information
    print("\n" + "=" * 80)
    print("COFFEE COMPARISON BY BALANCE SCORE")
    print("=" * 80)

    coffees_info = [
        ("HIGHEST BALANCE SCORE", highest_balance_coffee, highest_values, "#27AE60"),
        ("MIDDLE BALANCE SCORE", middle_balance_coffee, middle_values, "#F39C12"),
        ("LOWEST BALANCE SCORE", lowest_balance_coffee, lowest_values, "#E74C3C"),
    ]

    for title, coffee, values, color in coffees_info:
        print(f"\n{title}")
        print("-" * 80)
        print(f"Location:         {coffee['Location.Country']} - {coffee['Location.Region']}")
        print(f"Balance Score:    {coffee['Data.Scores.Balance']:.2f}")
        print(f"Total Score:      {coffee['Data.Scores.Total']:.2f}")

        variety = coffee["Data.Type.Variety"]
        if pd.notna(variety) and variety != "nan":
            print(f"Variety:          {variety}")

        processing = coffee["Data.Type.Processing method"]
        if pd.notna(processing) and processing != "nan":
            print(f"Processing:       {processing}")

        print(f"\nAttributes:")
        print("-" * 80)
        for label, value in zip(attribute_labels, values):
            bar_length = int(value * 2)
            bar = "█" * bar_length + "░" * (20 - bar_length)
            print(f"  {label:12s}: {value:5.2f}  [{bar}]")

    # Comparison statistics
    print("\n" + "=" * 80)
    print("COMPARISON STATISTICS")
    print("=" * 80)

    highest_avg = np.mean(highest_values)
    middle_avg = np.mean(middle_values)
    lowest_avg = np.mean(lowest_values)

    print(f"\nAverage Attribute Score:")
    print(f"  Highest Balance: {highest_avg:.2f}")
    print(f"  Middle Balance:  {middle_avg:.2f}")
    print(f"  Lowest Balance:  {lowest_avg:.2f}")

    print(f"\nDifference (Highest - Lowest): {highest_avg - lowest_avg:.2f} points")
    print(f"Difference (Highest - Middle): {highest_avg - middle_avg:.2f} points")

    # Individual attribute differences
    print(f"\nAttribute Differences (Highest vs Lowest Balance):")
    print("-" * 80)
    for label, highest_val, lowest_val in zip(attribute_labels, highest_values, lowest_values):
        diff = highest_val - lowest_val
        print(f"  {label:12s}: {highest_val:.2f} - {lowest_val:.2f} = {diff:+.2f}")

    # Balance score statistics
    print(f"\nBalance Score Statistics:")
    print("-" * 80)
    print(f"  Highest: {highest_balance_coffee['Data.Scores.Balance']:.2f}")
    print(f"  Middle:  {middle_balance_coffee['Data.Scores.Balance']:.2f}")
    print(f"  Lowest:  {lowest_balance_coffee['Data.Scores.Balance']:.2f}")
    print(f"  Range:   {highest_balance_coffee['Data.Scores.Balance'] - lowest_balance_coffee['Data.Scores.Balance']:.2f}")

    print("\n" + "=" * 80)

    # Return data
    return {
        "highest": {
            "country": highest_balance_coffee["Location.Country"],
            "region": highest_balance_coffee["Location.Region"],
            "balance_score": highest_balance_coffee["Data.Scores.Balance"],
            "total_score": highest_balance_coffee["Data.Scores.Total"],
            "attributes": {label: value for label, value in zip(attribute_labels, highest_values)},
        },
        "middle": {
            "country": middle_balance_coffee["Location.Country"],
            "region": middle_balance_coffee["Location.Region"],
            "balance_score": middle_balance_coffee["Data.Scores.Balance"],
            "total_score": middle_balance_coffee["Data.Scores.Total"],
            "attributes": {label: value for label, value in zip(attribute_labels, middle_values)},
        },
        "lowest": {
            "country": lowest_balance_coffee["Location.Country"],
            "region": lowest_balance_coffee["Location.Region"],
            "balance_score": lowest_balance_coffee["Data.Scores.Balance"],
            "total_score": lowest_balance_coffee["Data.Scores.Total"],
            "attributes": {label: value for label, value in zip(attribute_labels, lowest_values)},
        },
    }


if __name__ == "__main__":
    df = load_data()
    comparison_data = plot_balance_score_comparison(df)
