import pandas as pd
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load analysis results
sentiment_path = project_folder / "data" / "processed" / "sentiment_results.csv"
theme_path = project_folder / "data" / "processed" / "theme_results.csv"

sentiment_df = pd.read_csv(sentiment_path)
theme_df = pd.read_csv(theme_path)

# Calculate sentiment percentages for each brand
sentiment_summary = pd.crosstab(
    sentiment_df["app_name"],
    sentiment_df["sentiment"],
    normalize="index"
) * 100

sentiment_summary.columns = [
    f"{col}_Sentiment_Percent"
    for col in sentiment_summary.columns
]

# Identify the six theme columns
theme_columns = [
    "Response Quality",
    "Pricing and Free Limits",
    "Speed and Performance",
    "Reliability and Bugs",
    "User Experience",
    "Features and Functionality"
]

# Calculate theme percentages for each brand
theme_summary = (
    theme_df.groupby("app_name")[theme_columns]
    .mean() * 100
)

theme_summary.columns = [
    f"{col}_Percent"
    for col in theme_summary.columns
]

# Combine both analyses
brand_comparison = sentiment_summary.join(theme_summary)

# Save comparison
output_path = (
    project_folder
    / "data"
    / "processed"
    / "brand_comparison.csv"
)

brand_comparison.to_csv(output_path)

print("Brand comparison completed successfully!")
print("\nBrand-wise comparison:")
print(brand_comparison.round(2).to_string())

print("\nSaved to:", output_path)