
import pandas as pd

# Load fresh validation dataset
path = "data/processed/response_quality_fresh_validation_sample.csv"
df = pd.read_csv(path)

# Keep only reviews with clear human labels
clear = df[df["manual_label"].isin(["Relevant", "Not Relevant"])].copy()

# Calculate confusion matrix values
tp = (
    (clear["predicted_response_quality"] == True)
    & (clear["manual_label"] == "Relevant")
).sum()

fp = (
    (clear["predicted_response_quality"] == True)
    & (clear["manual_label"] == "Not Relevant")
).sum()

fn = (
    (clear["predicted_response_quality"] == False)
    & (clear["manual_label"] == "Relevant")
).sum()

tn = (
    (clear["predicted_response_quality"] == False)
    & (clear["manual_label"] == "Not Relevant")
).sum()

# Calculate evaluation metrics
precision = tp / (tp + fp) if (tp + fp) else 0
recall = tp / (tp + fn) if (tp + fn) else 0
f1 = (
    2 * precision * recall / (precision + recall)
    if (precision + recall) else 0
)
accuracy = (tp + tn) / len(clear) if len(clear) else 0

# Display results
print("FRESH RESPONSE QUALITY VALIDATION")
print("---------------------------------")
print("Total reviews:", len(df))
print("Clear reviews:", len(clear))
print("Unclear reviews:", df["manual_label"].eq("Unclear").sum())

print("\nConfusion Matrix:")
print("True Positives (TP):", tp)
print("False Positives (FP):", fp)
print("False Negatives (FN):", fn)
print("True Negatives (TN):", tn)

print("\nEvaluation Metrics:")
print(f"Precision: {precision:.2%}")
print(f"Recall:    {recall:.2%}")
print(f"F1 Score:  {f1:.2%}")
print(f"Accuracy:  {accuracy:.2%}")

# Show results separately for each brand
print("\nBRAND-WISE VALIDATION")
print("---------------------")

for brand in sorted(df["brand"].unique()):
    group = clear[clear["brand"] == brand]

    b_tp = (
        (group["predicted_response_quality"] == True)
        & (group["manual_label"] == "Relevant")
    ).sum()

    b_fp = (
        (group["predicted_response_quality"] == True)
        & (group["manual_label"] == "Not Relevant")
    ).sum()

    b_fn = (
        (group["predicted_response_quality"] == False)
        & (group["manual_label"] == "Relevant")
    ).sum()

    b_tn = (
        (group["predicted_response_quality"] == False)
        & (group["manual_label"] == "Not Relevant")
    ).sum()

    b_precision = b_tp / (b_tp + b_fp) if (b_tp + b_fp) else 0
    b_recall = b_tp / (b_tp + b_fn) if (b_tp + b_fn) else 0

    print(f"\n{brand}")
    print("Clear reviews:", len(group))
    print("TP:", b_tp, "| FP:", b_fp, "| FN:", b_fn, "| TN:", b_tn)
    print(f"Precision: {b_precision:.2%}")
    print(f"Recall:    {b_recall:.2%}")
