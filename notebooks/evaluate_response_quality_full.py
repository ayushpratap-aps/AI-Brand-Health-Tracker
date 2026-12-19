
import pandas as pd

# Load positive validation sample
positive = pd.read_csv(
    "data/processed/response_quality_manual_labels.csv"
)

# Load negative validation sample
negative = pd.read_csv(
    "data/processed/response_quality_negative_validation_sample.csv"
)

# Add the classifier's predicted result
positive["keyword_prediction"] = True
negative["keyword_prediction"] = False

# Combine both samples
df = pd.concat([positive, negative], ignore_index=True)

print("Combined validation dataset loaded!")
print("Dataset shape:", df.shape)

print("\nManual label counts:")
print(df["manual_label"].value_counts())

# Exclude unclear reviews from binary evaluation
clear_df = df[
    df["manual_label"].isin(["Relevant", "Not Relevant"])
].copy()

# Convert manual labels into binary values
clear_df["actual"] = (
    clear_df["manual_label"] == "Relevant"
)

# Calculate confusion matrix values
tp = (
    (clear_df["keyword_prediction"] == True) &
    (clear_df["actual"] == True)
).sum()

fp = (
    (clear_df["keyword_prediction"] == True) &
    (clear_df["actual"] == False)
).sum()

fn = (
    (clear_df["keyword_prediction"] == False) &
    (clear_df["actual"] == True)
).sum()

tn = (
    (clear_df["keyword_prediction"] == False) &
    (clear_df["actual"] == False)
).sum()

print("\nCONFUSION MATRIX COUNTS")
print("True Positives:", tp)
print("False Positives:", fp)
print("False Negatives:", fn)
print("True Negatives:", tn)

# Calculate evaluation metrics
precision = tp / (tp + fp) if (tp + fp) else 0
recall = tp / (tp + fn) if (tp + fn) else 0

f1 = (
    2 * precision * recall / (precision + recall)
    if (precision + recall) else 0
)

accuracy = (
    (tp + tn) / (tp + tn + fp + fn)
    if (tp + tn + fp + fn) else 0
)

print("\nEVALUATION METRICS")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-score:  {f1:.4f}")
print(f"Accuracy:  {accuracy:.4f}")

print("\nReviews excluded as Unclear:", len(df) - len(clear_df))
# Investigate false negative reviews

false_negatives = clear_df[
    (clear_df["keyword_prediction"] == False) &
    (clear_df["actual"] == True)
]

print("\nFALSE NEGATIVE REVIEWS")
print("Total:", len(false_negatives))

print(
    false_negatives[
        ["brand", "sample_number", "review_text"]
    ].to_string(index=False)
)
