
import pandas as pd
import re
import unicodedata

# 1. Load the updated predictions and manual validation samples
results = pd.read_csv("data/processed/theme_results.csv")

positive = pd.read_csv(
    "data/processed/response_quality_manual_labels.csv"
)

negative = pd.read_csv(
    "data/processed/response_quality_negative_validation_sample.csv"
)

# 2. Combine the two manually reviewed samples
manual = pd.concat(
    [positive, negative],
    ignore_index=True
)

print("Positive sample:", len(positive))
print("Negative sample:", len(negative))
print("Combined manual sample:", len(manual))

# 3. Convert sample brand names to dataset brand names
brand_map = {
    "ChatGPT": "ChatGPT_OpenAI",
    "Claude": "Claude_AI",
    "Gemini": "Google_Gemini",
    "Copilot": "Microsoft_Copilot"
}

manual["app_name"] = manual["brand"].map(brand_map)

# 4. Normalize text for safe matching
def normalize_text(text):
    text = unicodedata.normalize("NFKC", str(text))
    text = text.casefold()
    text = re.sub(r"\W+", " ", text)
    return " ".join(text.split())


# 5. Build exact-text and normalized-text lookup tables
exact_lookup = {}
normalized_lookup = {}

for app_name, content, prediction in zip(
    results["app_name"],
    results["content"],
    results["Response Quality"]
):
    exact_key = (app_name, str(content))
    normalized_key = (app_name, normalize_text(content))

    exact_lookup.setdefault(exact_key, set()).add(bool(prediction))
    normalized_lookup.setdefault(normalized_key, set()).add(bool(prediction))


# 6. Match every manual review to its NEW prediction

predictions = []
match_status = []

for _, row in manual.iterrows():

    app_name = row["app_name"]
    review_text = str(row["review_text"])

    exact_key = (app_name, review_text)
    normalized_key = (app_name, normalize_text(review_text))

    if exact_key in exact_lookup:
        matches = exact_lookup[exact_key]
        status = "Exact match"

    elif normalized_key in normalized_lookup:
        matches = normalized_lookup[normalized_key]
        status = "Normalized match"

    else:
        matches = set()
        status = "Unmatched"

    if len(matches) == 1:
        predictions.append(next(iter(matches)))
        match_status.append(status)

    elif len(matches) > 1:
        predictions.append(None)
        match_status.append("Ambiguous")

    else:
        predictions.append(None)
        match_status.append("Unmatched")


# These two lines MUST be outside the for loop
manual["keyword_prediction"] = predictions
manual["match_status"] = match_status


# 7. Show matching results
print("\nMATCHING RESULTS:")
print(manual["match_status"].value_counts(dropna=False))

unmatched = manual[
    manual["keyword_prediction"].isna()
]

if len(unmatched) > 0:
    print("\nReviews that could not be matched safely:")
    print(
        unmatched[
            ["brand", "review_text", "manual_label", "match_status"]
        ].to_string(index=False)
    )

# 8. Keep only safely matched, clearly labelled reviews
clear = manual[
    manual["keyword_prediction"].notna()
    & manual["manual_label"].isin(["Relevant", "Not Relevant"])
].copy()

# 9. Calculate confusion matrix values
TP = (
    (clear["keyword_prediction"] == True)
    & (clear["manual_label"] == "Relevant")
).sum()

FP = (
    (clear["keyword_prediction"] == True)
    & (clear["manual_label"] == "Not Relevant")
).sum()

FN = (
    (clear["keyword_prediction"] == False)
    & (clear["manual_label"] == "Relevant")
).sum()

TN = (
    (clear["keyword_prediction"] == False)
    & (clear["manual_label"] == "Not Relevant")
).sum()

# 10. Calculate evaluation metrics
precision = TP / (TP + FP) if TP + FP else 0
recall = TP / (TP + FN) if TP + FN else 0

f1 = (
    2 * precision * recall / (precision + recall)
    if precision + recall else 0
)

accuracy = (
    (TP + TN) / len(clear)
    if len(clear) else 0
)

print("\nUPDATED RESPONSE QUALITY EVALUATION")
print("-----------------------------------")
print("Total manually reviewed:", len(manual))
print("Safely matched:", manual["keyword_prediction"].notna().sum())
print("Unclear labels:", (manual["manual_label"] == "Unclear").sum())
print("Clear matched reviews used:", len(clear))

print("\nConfusion Matrix:")
print("True Positive:", TP)
print("False Positive:", FP)
print("False Negative:", FN)
print("True Negative:", TN)

print("\nUpdated Metrics:")
print(f"Precision: {precision:.4f} ({precision * 100:.2f}%)")
print(f"Recall:    {recall:.4f} ({recall * 100:.2f}%)")
print(f"F1 Score:  {f1:.4f} ({f1 * 100:.2f}%)")
print(f"Accuracy:  {accuracy:.4f} ({accuracy * 100:.2f}%)")

# 11. Save the detailed evaluation for project records
manual.to_csv(
    "data/processed/response_quality_updated_evaluation.csv",
    index=False
)

print("\nDetailed evaluation saved successfully!")
