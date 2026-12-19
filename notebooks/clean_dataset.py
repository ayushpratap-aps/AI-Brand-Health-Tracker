import pandas as pd
from pathlib import Path

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Load the original dataset
file_path = project_folder / "data" / "raw" / "reviews_all_GenAI.csv"
df = pd.read_csv(file_path, low_memory=False)

print("Original dataset loaded successfully!")
print("Original shape:", df.shape)

# Select the four AI brands for our project
selected_apps = [
    "ChatGPT_OpenAI",
    "Google_Gemini",
    "Microsoft_Copilot",
    "Claude_AI"
]

df = df[df["app_name"].isin(selected_apps)].copy()

print("\nSelected AI brands:")
print(df["app_name"].value_counts())

print("\nFiltered dataset shape:", df.shape)

# Remove reviews with missing text
df = df.dropna(subset=["content"])
print("Duplicate review texts:", df["content"].duplicated().sum())
print("Duplicate texts within the same brand:", df.duplicated(subset=["app_name", "content"]).sum())
print("\nExamples of repeated reviews:")
print(
    df[df.duplicated(subset=["app_name", "content"], keep=False)]
    [["app_name", "content", "score"]]
    .head(10)
)
print("\nRepeated reviews with different ratings:")

repeated = df[df.duplicated(
    subset=["app_name", "content"], keep=False
)]

rating_check = repeated.groupby(
    ["app_name", "content"]
)["score"].nunique()

print(rating_check[rating_check > 1].head(10))
print("\nReview length distribution:")
print(df["content"].str.len().describe())
print("Reviews shorter than 5 characters:", (df["content"].str.len() < 5).sum())
print("\nRating distribution:")
print(df["score"].value_counts().sort_index())
print("\nRating distribution by brand:")
print(pd.crosstab(df["app_name"], df["score"]))
rating_percentage = pd.crosstab(
    df["app_name"],
    df["score"],
    normalize="index"
) * 100

print("\nRating percentages by brand:")
print(rating_percentage.round(2))
df["raw_text"] = df["content"]
print("Do both columns match?", (df["content"] == df["raw_text"]).all())

# Remove duplicate reviews
print("Duplicate review IDs:", df["review_id"].duplicated().sum())
df = df.drop_duplicates(subset=["review_id"])

# Remove unnecessary personal information and unused columns
df = df.drop(columns=[
    "user_name",
    "user_image",
    "reply_content",
    "replied_at_utc",
    "replied_at_ist"
])

# Keep only useful columns
df = df[[
    "app_name",
    "content",
    "raw_text",
    "score",
    "thumbs_up_count",
    "at_utc",
    "scrape_lang",
    "scrape_country",
    "review_id"
]]

print("\nCLEANING COMPLETED!")
print("Cleaned dataset shape:", df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Create the processed data folder
output_folder = project_folder / "data" / "processed"
output_folder.mkdir(parents=True, exist_ok=True)

# Save the cleaned dataset
output_file = output_folder / "cleaned_reviews.csv"
df.to_csv(output_file, index=False)

print("\nCleaned dataset saved successfully!")
print("Saved location:", output_file)