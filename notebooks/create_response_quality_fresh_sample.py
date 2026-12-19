
import pandas as pd
import re
import unicodedata

# 1. Load the latest predictions
df = pd.read_csv("data/processed/theme_results.csv")

# 2. Load previous samples so we don't reuse their reviews
positive = pd.read_csv(
    "data/processed/response_quality_manual_labels.csv"
)

negative = pd.read_csv(
    "data/processed/response_quality_negative_validation_sample.csv"
)

# 3. Map brand names
brand_map = {
    "ChatGPT": "ChatGPT_OpenAI",
    "Claude": "Claude_AI",
    "Gemini": "Google_Gemini",
    "Copilot": "Microsoft_Copilot"
}

# 4. Normalize review text for duplicate checking
def normalize_text(text):
    text = unicodedata.normalize("NFKC", str(text))
    text = text.casefold()
    text = re.sub(r"\W+", " ", text)
    return " ".join(text.split())

# 5. Identify reviews already used
old_reviews = pd.concat(
    [positive, negative],
    ignore_index=True
)

old_reviews["app_name"] = old_reviews["brand"].map(brand_map)

used_reviews = set()

for _, row in old_reviews.iterrows():
    key = (
        row["app_name"],
        normalize_text(row["review_text"])
    )
    used_reviews.add(key)

# 6. Remove previously reviewed and duplicate reviews
df["normalized_content"] = df["content"].apply(normalize_text)

df = df[
    ~df.apply(
        lambda row: (
            row["app_name"],
            row["normalized_content"]
        ) in used_reviews,
        axis=1
    )
].copy()

df = df.drop_duplicates(
    subset=["app_name", "normalized_content"]
)

# 7. Select 10 reviews from each brand and prediction group
sampled_groups = []

for app_name in brand_map.values():

    for prediction in [True, False]:

        group = df[
            (df["app_name"] == app_name)
            & (df["Response Quality"] == prediction)
        ]

        if len(group) < 10:
            raise ValueError(
                f"Not enough reviews for {app_name}, "
                f"prediction={prediction}"
            )

        sample = group.sample(
            n=10,
            random_state=42
        ).copy()

        sample["predicted_response_quality"] = prediction

        sample["sample_number"] = range(1, 11)

        sampled_groups.append(sample)

# 8. Combine all selected reviews
fresh_sample = pd.concat(
    sampled_groups,
    ignore_index=True
)

# 9. Add brand names for easier manual review
reverse_brand_map = {
    value: key for key, value in brand_map.items()
}

fresh_sample["brand"] = fresh_sample["app_name"].map(
    reverse_brand_map
)

fresh_sample["manual_label"] = ""

# 10. Keep only the required columns
fresh_sample = fresh_sample[
    [
        "brand",
        "app_name",
        "sample_number",
        "predicted_response_quality",
        "content",
        "manual_label"
    ]
]

fresh_sample = fresh_sample.rename(
    columns={"content": "review_text"}
)

# 11. Save separately without overwriting old files
output_path = (
    "data/processed/response_quality_fresh_validation_sample.csv"
)

fresh_sample.to_csv(output_path, index=False)

# 12. Display results
print("Fresh validation sample created successfully!")

print("\nSample shape:")
print(fresh_sample.shape)

print("\nReviews per brand and prediction:")
print(
    fresh_sample.groupby(
        ["brand", "predicted_response_quality"]
    ).size()
)

print("\nManual label column:")
print(fresh_sample["manual_label"].value_counts(dropna=False))

print("\nSaved to:", output_path)
