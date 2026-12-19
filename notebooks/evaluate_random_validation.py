
import pandas as pd
from pathlib import Path
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    classification_report
)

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

# Check that all files contain the same reviews in the same order
assert human_df["content"].equals(vader_df["content"])
assert human_df["content"].equals(roberta_df["content"])
assert human_df["app_name"].equals(vader_df["app_name"])
assert human_df["app_name"].equals(roberta_df["app_name"])

# Keep only labels supported by both models
clear_labels = ["Negative", "Neutral", "Positive"]

evaluation_df = human_df[
    human_df["human_sentiment"].isin(clear_labels)
].copy()

# Add model predictions
evaluation_df["vader_sentiment"] = vader_df.loc[
    evaluation_df.index, "vader_sentiment"
]

evaluation_df["roberta_sentiment"] = roberta_df.loc[
    evaluation_df.index, "roberta_sentiment"
]

y_true = evaluation_df["human_sentiment"]

print("TOTAL HUMAN-LABELLED REVIEWS:", len(human_df))
print("REVIEWS USED FOR EVALUATION:", len(evaluation_df))
print("REVIEWS EXCLUDED (Mixed and Unclear):",
      len(human_df) - len(evaluation_df))

for model_name, prediction_column in [
    ("VADER", "vader_sentiment"),
    ("RoBERTa", "roberta_sentiment")
]:

    y_pred = evaluation_df[prediction_column]

    print("\n" + "=" * 50)
    print(model_name, "EVALUATION")
    print("=" * 50)

    print("\nAccuracy:", round(accuracy_score(y_true, y_pred), 4))

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_true, y_pred, labels=clear_labels))

    print("\nClassification Report:")
    print(classification_report(
        y_true,
        y_pred,
        labels=clear_labels,
        zero_division=0
    ))
