import re
import unicodedata
def normalize_text(text):
    text = unicodedata.normalize("NFKC", str(text))
    text = text.casefold()
    text = re.sub(r"\W+", " ", text)
    text = " ".join(text.split())
    return text
import re
import unicodedata
def normalize_text(text):

    text = unicodedata.normalize("NFKC", str(text))

    text = text.casefold()

    text = re.sub(r"\W+", " ", text)

    text = " ".join(text.split())

    return text
import pandas as pd

# Load manually labelled reviews
df = pd.read_csv(
    "data/processed/response_quality_manual_labels.csv"
)

print("Manual validation dataset loaded successfully!")

print("\nDataset shape:")
print(df.shape)

print("\nClassification counts:")
print(df["manual_label"].value_counts())

print("\nFirst five reviews:")
print(df.head())
# Load theme analysis results
theme_df = pd.read_csv(
    "data/processed/theme_results.csv"
)

print("\nTheme dataset shape:")
print(theme_df.shape)

print("\nAvailable columns:")
print(theme_df.columns.tolist())

# Convert manual brand names to theme dataset brand names
brand_mapping = {
    "ChatGPT": "ChatGPT_OpenAI",
    "Claude": "Claude_AI",
    "Gemini": "Google_Gemini",
    "Copilot": "Microsoft_Copilot"
}

df["app_name"] = df["brand"].map(brand_mapping)

# Normalize manual review text
df["match_text"] = df["review_text"].apply(normalize_text)

# Prepare theme dataset
theme_comparison = theme_df[
    ["app_name", "content", "Response Quality"]
].copy()

# Normalize theme review text
theme_comparison["match_text"] = (
    theme_comparison["content"].apply(normalize_text)
)

# Check for conflicting predictions after normalization
conflicts = theme_comparison.groupby(
    ["app_name", "match_text"]
)["Response Quality"].nunique()

print(
    "\nConflicting normalized reviews:",
    (conflicts > 1).sum()
)
conflict_keys = conflicts[conflicts > 1].index

conflict_details = (
    theme_comparison
    .set_index(["app_name", "match_text"])
    .loc[conflict_keys]
    .reset_index()
)

print("\nCONFLICT DETAILS:")
print(
    conflict_details[
        ["app_name", "content", "Response Quality"]
    ].to_string(index=False)
)
# STEP 1: Exact text matching
exact_theme = theme_df[
    ["app_name", "content", "Response Quality"]
].drop_duplicates(
    subset=["app_name", "content"]
)

comparison = df.merge(
    exact_theme,
    left_on=["app_name", "review_text"],
    right_on=["app_name", "content"],
    how="left",
    validate="many_to_one"
)

# STEP 2: Keep only unambiguous normalized matches
safe_theme = theme_comparison[
    ~theme_comparison.duplicated(
        subset=["app_name", "match_text"],
        keep=False
    )
].copy()

# STEP 3: Find reviews that exact matching missed
unmatched_mask = comparison["Response Quality"].isna()

fallback = comparison.loc[
    unmatched_mask, ["app_name", "match_text"]
].merge(
    safe_theme[
        ["app_name", "match_text", "Response Quality"]
    ],
    on=["app_name", "match_text"],
    how="left",
    validate="many_to_one"
)

# STEP 4: Fill predictions for unmatched reviews
comparison.loc[
    unmatched_mask, "Response Quality"
] = fallback["Response Quality"].values

print("\nFINAL MATCHING RESULTS")
print("Total reviews:", len(comparison))
print("Matched:", comparison["Response Quality"].notna().sum())
print("Unmatched:", comparison["Response Quality"].isna().sum())
print("\nKEYWORD PREDICTION DISTRIBUTION:")

print(
    comparison["Response Quality"].value_counts(
        dropna=False
    )
)

print("\nMANUAL LABEL VS KEYWORD PREDICTION:")

print(
    pd.crosstab(
        comparison["manual_label"],
        comparison["Response Quality"],
        margins=True
    )
)
# Preliminary precision calculation
clear_reviews = comparison[
    comparison["manual_label"].isin(
        ["Relevant", "Not Relevant"]
    )
]

true_positive = (
    clear_reviews["manual_label"] == "Relevant"
).sum()

false_positive = (
    clear_reviews["manual_label"] == "Not Relevant"
).sum()

precision = true_positive / (
    true_positive + false_positive
)

print("\nPRELIMINARY RESPONSE QUALITY PRECISION")
print("Relevant matches:", true_positive)
print("Not relevant matches:", false_positive)
print("Unclear reviews excluded:", 40 - len(clear_reviews))
print(f"Precision: {precision:.2%}")