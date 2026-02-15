# Coffee Data Analysis Project

A Python-based analysis of coffee quality metrics across different countries, regions, and growing conditions. Data source: Coffee Quality Institute (CQI) dataset.

## Project Structure

```
gh-copilot-cli/
├── src/                          # Python analysis scripts
│   ├── helpers.py               # Reusable helper functions
│   ├── analyze_coffee.py         # Basic coffee data analysis
│   ├── altitude_analysis.py      # Altitude impact on coffee quality
│   ├── country_acidity_analysis.py
│   ├── country_body_analysis.py
│   ├── country_sweetness_analysis.py
│   ├── data_insights.py          # Country quality analysis
│   ├── visualize_quality.py      # All countries quality chart
│   └── top5_countries_quality.py # Top 5 countries chart
├── data/                         # Data files
│   └── coffee.csv               # Coffee dataset
├── output/                       # Generated visualizations
│   ├── country_quality_chart.png
│   └── top5_countries_quality_chart.png
├── venv/                        # Python virtual environment
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install pandas numpy scipy matplotlib
```

## Running Analysis Scripts

All scripts should be run from the `src/` directory:

```bash
cd src
python analyze_coffee.py           # Basic dataset overview
python data_insights.py            # Country quality rankings
python altitude_analysis.py        # Altitude impact analysis
python country_body_analysis.py    # Country vs Body score
python country_acidity_analysis.py # Country vs Acidity score
python country_sweetness_analysis.py # Country vs Sweetness score
python visualize_quality.py        # Generate all countries chart
python top5_countries_quality.py   # Generate top 5 countries chart
```

## Analysis Modules

### Core Utilities
- **helpers.py**: Shared functions for data loading, filtering, and output management

### Basic Analysis
- **analyze_coffee.py**: Overview of dataset, quality metrics, species types, and temporal trends

### Country Correlations
- **data_insights.py**: Highest-rated coffee producing countries with quality tiers
- **country_body_analysis.py**: Country impact on coffee body score
- **country_acidity_analysis.py**: Country impact on coffee acidity
- **country_sweetness_analysis.py**: Country impact on coffee sweetness

### Environmental Factors
- **altitude_analysis.py**: How farm altitude affects overall coffee quality

### Visualizations
- **visualize_quality.py**: Horizontal bar chart of all countries by quality score
- **top5_countries_quality.py**: Focused chart of top 5 producing countries

## Code Organization

### Helpers Module (`helpers.py`)
The project uses a centralized helpers module to reduce code duplication:

- `load_data()` - Load coffee dataset from CSV
- `filter_countries_by_sample_count()` - Filter countries by minimum samples
- `print_filtering_summary()` - Display filtering statistics
- `get_quality_attributes()` - Get list of quality metrics
- `ensure_output_directory()` - Create output directory if needed

This modular approach makes the codebase more maintainable and consistent.

## Dataset

The coffee dataset contains quality ratings and production information for coffee samples from multiple countries, including:
- Quality scores (aroma, flavor, acidity, body, balance, uniformity, sweetness)
- Location data (country, region, altitude)
- Production metrics (bags, weight)
- Processing methods and coffee varieties
- Year of harvest

## Requirements

- Python 3.7+
- pandas
- numpy
- scipy (for statistical tests)
- matplotlib (for visualizations)
