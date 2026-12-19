import pandas as pd

# Load theme results
df = pd.read_csv(
    "data/processed/theme_results.csv"
)

# Select reviews NOT detected by Response Quality keywords
negative_df = df[
    df["Response Quality"] == False
].copy()

# Select 10 random reviews from each brand
sample = (
    negative_df
    .groupby("app_name", group_keys=False)
    .sample(n=10, random_state=42)
    .copy()
)

# Convert internal app names to readable brand names
brand_mapping = {
    "ChatGPT_OpenAI": "ChatGPT",
    "Claude_AI": "Claude",
    "Google_Gemini": "Gemini",
    "Microsoft_Copilot": "Copilot"
}

sample["brand"] = sample["app_name"].map(brand_mapping)

# Number reviews from 1 to 10 within each brand
sample["sample_number"] = (
    sample.groupby("brand").cumcount() + 1
)

# Prepare manual validation file
validation_sample = sample[
    ["brand", "sample_number", "content"]
].rename(
    columns={"content": "review_text"}
)

validation_sample["manual_label"] = ""

# Save CSV
validation_sample.to_csv(
    "data/processed/response_quality_negative_validation_sample.csv",
    index=False
)

print("Negative validation sample created successfully!")
print("\nSample shape:")
print(validation_sample.shape)

print("\nReviews per brand:")
print(validation_sample["brand"].value_counts())

print("\nFirst five reviews:")
print(validation_sample.head().to_string(index=False))
import pandas as pd

df = pd.read_csv(
    "data/processed/response_quality_negative_validation_sample.csv"
)

print(
    df[df["brand"] == "Claude"][
        ["sample_number", "review_text"]
    ].to_string(index=False)
)
print(
    df[df["brand"] == "Gemini"][
        ["sample_number", "review_text"]
    ].to_string(index=False)
)
print(
    df[
        (df["brand"] == "Gemini") &
        (df["sample_number"] > 5)
    ][["sample_number", "review_text"]].to_string(index=False)
)
print(
    df[df["brand"] == "Copilot"][
        ["sample_number", "review_text"]
    ].to_string(index=False)
)
print(
    df[
        (df["brand"] == "ChatGPT") &
        (df["sample_number"] > 5)
    ][["sample_number", "review_text"]].to_string(index=False)
)