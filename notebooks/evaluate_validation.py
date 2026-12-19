import pandas as pd
from pathlib import Path
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score
)

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed" / "validation_sample.csv"
)

df = pd.read_csv(file_path)

# Keep only reviews with clear human labels
clear_labels = ["Positive", "Negative", "Neutral"]

evaluation_df = df[
    df["human_sentiment"].isin(clear_labels)
].copy()

print("VADER VALIDATION")
print("----------------")

print("Total validation reviews:", len(df))
print("Reviews used for evaluation:", len(evaluation_df))
print("Reviews excluded (Mixed/Unclear):", len(df) - len(evaluation_df))

y_true = evaluation_df["human_sentiment"]
y_pred = evaluation_df["sentiment"]

labels = ["Negative", "Neutral", "Positive"]

print("\nCONFUSION MATRIX:")
print(confusion_matrix(y_true, y_pred, labels=labels))

print("\nCLASSIFICATION REPORT:")
print(classification_report(
    y_true,
    y_pred,
    labels=labels,
    zero_division=0
))

print("ACCURACY:")
print(accuracy_score(y_true, y_pred))
print("\nREVIEWS WHERE VADER DISAGREES WITH HUMAN LABELS:")

disagreements = evaluation_df[
    evaluation_df["human_sentiment"] != evaluation_df["sentiment"]
]

print("Total disagreements:", len(disagreements))

print(
    disagreements[
        ["app_name", "content", "sentiment", "human_sentiment"]
    ].to_string(index=False)
)