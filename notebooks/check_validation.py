import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "data" / "processed" / "validation_sample.csv"

df = pd.read_csv(file_path)

print("VALIDATION DATASET CHECK")
print("------------------------")

print("Dataset shape:", df.shape)
print("Total reviews:", len(df))

print("\nMissing human labels:")
print(df["human_sentiment"].isnull().sum())

print("\nHuman label distribution:")
print(df["human_sentiment"].value_counts(dropna=False))

print("\nReviews per brand:")
print(df["app_name"].value_counts())

print("\nPredicted vs Human Sentiment:")
print(pd.crosstab(df["sentiment"], df["human_sentiment"]))

valid_labels = ["Positive", "Negative", "Neutral", "Mixed", "Unclear"]

invalid = df.loc[
    ~df["human_sentiment"].isin(valid_labels),
    "human_sentiment"
].unique()

print("\nInvalid labels:", invalid)