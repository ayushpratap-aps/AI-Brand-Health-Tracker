
import pandas as pd
from pathlib import Path

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Load sentiment analysis results
file_path = project_folder / "data" / "processed" / "sentiment_results.csv"
df = pd.read_csv(file_path)

print("Sentiment results loaded!")
print("Dataset shape:", df.shape)

# Select 5 reviews from each brand and sentiment category
sample_df = (
    df.groupby(["app_name", "sentiment"], group_keys=False)
      .sample(n=5, random_state=42)
)

# Add an empty column for human classification
sample_df["human_sentiment"] = ""

# Keep only the columns needed for validation
sample_df = sample_df[
    ["app_name", "content", "sentiment", "human_sentiment"]
]

# Save the validation sample
output_file = (
    project_folder / "data" / "processed" / "validation_sample.csv"
)

sample_df.to_csv(output_file, index=False)

print("\nValidation sample created successfully!")
print("Total reviews:", len(sample_df))
print("\nReviews per brand and predicted sentiment:")
print(pd.crosstab(sample_df["app_name"], sample_df["sentiment"]))
print("\nSaved location:", output_file)
