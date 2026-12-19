import pandas as pd
from pathlib import Path
from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score
)

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed" / "roberta_validation.csv"
)

df = pd.read_csv(file_path)

labels = ["Negative", "Neutral", "Positive"]

y_true = df["human_sentiment"]
y_pred = df["roberta_sentiment"]

print("ROBERТА VALIDATION RESULTS")

print("\nConfusion Matrix:")
print(confusion_matrix(y_true, y_pred, labels=labels))

print("\nClassification Report:")
print(classification_report(
    y_true,
    y_pred,
    labels=labels,
    zero_division=0
))

accuracy = accuracy_score(y_true, y_pred)

print("\nOverall Accuracy:", round(accuracy * 100, 2), "%")