
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent
data_folder = project_folder / "data" / "processed"

human_df = pd.read_csv(
    data_folder / "random_validation_sample.csv"
)

vader_df = pd.read_csv(
    data_folder / "vader_random_validation.csv"
)

roberta_df = pd.read_csv(
    data_folder / "roberta_random_validation.csv"
)

# Keep reviews with clear human labels
clear_labels = ["Positive", "Negative", "Neutral"]

df = human_df[
    human_df["human_sentiment"].isin(clear_labels)
].copy()

df["vader_sentiment"] = vader_df.loc[df.index, "vader_sentiment"]
df["roberta_sentiment"] = roberta_df.loc[df.index, "roberta_sentiment"]

# Identify correct and incorrect predictions
df["vader_correct"] = (
    df["human_sentiment"] == df["vader_sentiment"]
)

df["roberta_correct"] = (
    df["human_sentiment"] == df["roberta_sentiment"]
)

# Categorise model outcomes
def classify_case(row):
    if row["vader_correct"] and row["roberta_correct"]:
        return "Both Correct"
    elif row["vader_correct"] and not row["roberta_correct"]:
        return "Only VADER Correct"
    elif not row["vader_correct"] and row["roberta_correct"]:
        return "Only RoBERTa Correct"
    else:
        return "Both Wrong"

df["comparison"] = df.apply(classify_case, axis=1)

print("MODEL DISAGREEMENT ANALYSIS")
print("\nTotal evaluated reviews:", len(df))

print("\nComparison results:")
print(df["comparison"].value_counts())

print("\nDetailed model disagreements:")

disagreements = df[
    df["vader_sentiment"] != df["roberta_sentiment"]
]

print(
    disagreements[
        [
            "app_name",
            "content",
            "human_sentiment",
            "vader_sentiment",
            "roberta_sentiment"
        ]
    ].to_string(index=False)
)

# Save the complete analysis
output_file = (
    data_folder / "model_disagreement_analysis.csv"
)

df.to_csv(output_file, index=False)

print("\nAnalysis saved:", output_file)
print("\nREVIEWS WHERE BOTH MODELS WERE WRONG:")

both_wrong = df[df["comparison"] == "Both Wrong"]

print(
    both_wrong[
        [
            "app_name",
            "content",
            "human_sentiment",
            "vader_sentiment",
            "roberta_sentiment"
        ]
    ].to_string(index=False)
)