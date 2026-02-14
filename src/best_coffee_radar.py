import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
from helpers import load_data, get_project_root


def plot_best_coffee_radar(df, output_file=None):
    """
    Find the coffee with highest total score and create a radar chart
    comparing its flavor attributes.

    Args:
        df (pd.DataFrame): Coffee dataset
        output_file (str): Output file path. If None, uses default.

    Returns:
        dict: Dictionary containing the best coffee data and attributes
    """
    # Set default output path if not provided
    if output_file is None:
        project_root = get_project_root()
        output_file = os.path.join(project_root, "output", "best_coffee_radar.png")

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
        "Data.Scores.Balance",
    ]

    attribute_labels = ["Aroma", "Flavor", "Aftertaste", "Acidity", "Body", "Balance"]

    # Filter coffees with non-zero values in all attributes
    df_valid = df[(df[attributes] > 0).all(axis=1)].copy()

    # Find coffee with highest total score from valid data
    best_coffee_idx = df_valid["Data.Scores.Total"].idxmax()
    best_coffee = df_valid.loc[best_coffee_idx]

    # Extract values for the best coffee
    values = [best_coffee[attr] for attr in attributes]

    # Number of variables
    num_vars = len(attributes)

    # Compute angle for each axis
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    angles += angles[:1]  # Complete the circle

    # Complete the values list to close the polygon
    values += values[:1]

    # Create figure and axis with polar projection
    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw=dict(projection="polar"))

    # Plot data
    ax.plot(angles, values, "o-", linewidth=2.5, color="#2E86AB", label="Attributes")
    ax.fill(angles, values, alpha=0.3, color="#2E86AB")

    # Set labels
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(attribute_labels, size=12, weight="bold")

    # Set y-axis limits and labels
    ax.set_ylim(0, 10)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(["2", "4", "6", "8", "10"], size=10)

    # Grid settings
    ax.grid(True, linestyle="--", alpha=0.7, linewidth=1)

    # Add value labels on the plot
    for angle, value, label in zip(angles[:-1], values[:-1], attribute_labels):
        ax.text(
            angle,
            value + 0.3,
            f"{value:.2f}",
            ha="center",
            va="center",
            fontsize=10,
            weight="bold",
            bbox=dict(boxstyle="round,pad=0.3", facecolor="yellow", alpha=0.3),
        )

    # Title with coffee information
    country = best_coffee["Location.Country"]
    region = best_coffee["Location.Region"]
    total_score = best_coffee["Data.Scores.Total"]
    variety = best_coffee["Data.Type.Variety"]
    processing = best_coffee["Data.Type.Processing method"]

    title_text = f"Best Coffee: {country} - {region}\n"
    title_text += f"Total Score: {total_score:.2f}/100\n"
    if pd.notna(variety) and variety != "nan":
        title_text += f"Variety: {variety} | "
    if pd.notna(processing) and processing != "nan":
        title_text += f"Processing: {processing}"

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

    # Prepare return data
    result = {
        "country": country,
        "region": region,
        "total_score": total_score,
        "variety": variety,
        "processing": processing,
        "attributes": {
            label: value for label, value in zip(attribute_labels, values[:-1])
        },
    }

    # Print detailed information
    print("\n" + "=" * 70)
    print("BEST COFFEE - DETAILED ANALYSIS")
    print("=" * 70)
    print(f"\nLocation:         {country} - {region}")
    print(f"Total Score:      {total_score:.2f}/100")
    if pd.notna(variety) and variety != "nan":
        print(f"Variety:          {variety}")
    if pd.notna(processing) and processing != "nan":
        print(f"Processing:       {processing}")

    print(f"\nFlavor Attributes:")
    print("-" * 70)
    for label, value in zip(attribute_labels, values[:-1]):
        bar_length = int(value * 2)
        bar = "█" * bar_length + "░" * (20 - bar_length)
        print(f"  {label:12s}: {value:5.2f}  [{bar}]")

    print("\n" + "=" * 70)

    return result


if __name__ == "__main__":
    df = load_data()
    best_coffee_data = plot_best_coffee_radar(df)
