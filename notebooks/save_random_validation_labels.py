
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed"
    / "random_validation_sample.csv"
)

df = pd.read_csv(file_path)

labels_by_brand = {
    "ChatGPT_OpenAI": [
        "Positive", "Positive", "Positive", "Positive", "Positive",
        "Positive", "Positive", "Positive", "Positive", "Positive",
        "Positive", "Positive", "Unclear", "Positive", "Positive",
        "Positive", "Negative", "Positive", "Mixed", "Negative",
        "Positive", "Positive", "Positive", "Positive", "Positive"
    ],

    "Claude_AI": [
        "Positive", "Positive", "Negative", "Mixed", "Positive",
        "Positive", "Positive", "Negative", "Mixed", "Positive",
        "Positive", "Positive", "Positive", "Positive", "Negative",
        "Positive", "Positive", "Positive", "Positive", "Positive",
        "Negative", "Positive", "Positive", "Positive", "Mixed"
    ],

    "Google_Gemini": [
        "Negative", "Negative", "Positive", "Mixed", "Positive",
        "Positive", "Positive", "Positive", "Negative", "Unclear",
        "Positive", "Positive", "Negative", "Positive", "Mixed",
        "Positive", "Positive", "Positive", "Positive", "Positive",
        "Unclear", "Positive", "Positive", "Positive", "Positive"
    ],

    "Microsoft_Copilot": [
        "Positive", "Negative", "Mixed", "Positive", "Mixed",
        "Positive", "Mixed", "Positive", "Negative", "Positive",
        "Neutral", "Positive", "Positive", "Positive", "Positive",
        "Unclear", "Positive", "Neutral", "Positive", "Positive",
        "Positive", "Positive", "Positive", "Positive", "Negative"
    ]
}

# Assign labels in the existing order within each brand
for brand, labels in labels_by_brand.items():
    indices = df.index[df["app_name"] == brand]

    if len(indices) != len(labels):
        raise ValueError(
            f"{brand}: expected {len(labels)} reviews, "
            f"but found {len(indices)}."
        )

    df.loc[indices, "human_sentiment"] = labels

# Save the updated CSV
df.to_csv(file_path, index=False)

print("Human labels saved successfully!")
print("\nTotal reviews:", len(df))
print("\nHuman sentiment distribution:")
print(df["human_sentiment"].value_counts())

print("\nLabels by brand:")
print(pd.crosstab(df["app_name"], df["human_sentiment"]))

print("\nMissing labels:", df["human_sentiment"].isna().sum())
print("Saved file:", file_path)
