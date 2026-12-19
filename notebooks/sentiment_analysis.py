import pandas as pd
from pathlib import Path
from nltk.sentiment import SentimentIntensityAnalyzer

# Locate the project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned dataset
file_path = project_folder / "data" / "processed" / "cleaned_reviews.csv"
df = pd.read_csv(file_path)

print("Cleaned dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Initialize VADER sentiment analyzer
sia = SentimentIntensityAnalyzer()

print("\nVADER sentiment analyzer initialized successfully!")

# Calculate sentiment scores for each review
df["sentiment_score"] = df["content"].apply(
    lambda review: sia.polarity_scores(str(review))["compound"]
)

print("\nSentiment scores calculated successfully!")

print("\nFirst 5 sentiment scores:")
print(df[["app_name", "content", "sentiment_score"]].head())

# Assign sentiment labels based on compound scores
def classify_sentiment(score):
    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"


df["sentiment"] = df["sentiment_score"].apply(classify_sentiment)

print("\nSentiment classification completed!")

print("\nSentiment distribution:")
print(df["sentiment"].value_counts())

# Calculate sentiment distribution for each AI brand
brand_sentiment = pd.crosstab(
    df["app_name"],
    df["sentiment"]
)

print("\nSENTIMENT COMPARISON BY AI BRAND:")
print(brand_sentiment)

# Calculate sentiment percentages for each brand
brand_percentage = pd.crosstab(
    df["app_name"],
    df["sentiment"],
    normalize="index"
) * 100

print("\nSENTIMENT PERCENTAGE BY AI BRAND:")
print(brand_percentage.round(2))

# Display total reviews for each brand
print("\nTOTAL REVIEWS PER BRAND:")
print(df["app_name"].value_counts())

# Save sentiment analysis results
output_folder = project_folder / "data" / "processed"

output_file = output_folder / "sentiment_results.csv"

df.to_csv(output_file, index=False)

print("\nSentiment results saved successfully!")
print("Saved location:", output_file)
# Compare star ratings with VADER sentiment

print("\nSTAR RATING vs VADER SENTIMENT:")

comparison = pd.crosstab(
    df["score"],
    df["sentiment"]
)

print(comparison)

# Investigate five-star reviews with negative sentiment

print("\nFIVE-STAR REVIEWS WITH NEGATIVE SENTIMENT:")

mismatch = df[
    (df["score"] == 5) &
    (df["sentiment"] == "Negative")
]

print(mismatch[["app_name", "content", "score", "sentiment_score"]].head(15))
# Count five-star reviews classified as negative for each brand

print("\nFIVE-STAR NEGATIVE SENTIMENT BY BRAND:")

brand_mismatch = mismatch.groupby("app_name").size()

print(brand_mismatch)
# Calculate mismatch percentage for each brand

brand_mismatch_percentage = (
    brand_mismatch / df.groupby("app_name").size()
) * 100

print("\nFIVE-STAR NEGATIVE MISMATCH PERCENTAGE:")
print(brand_mismatch_percentage.round(2))
# Calculate negative sentiment percentage among five-star reviews

five_star_counts = df[df["score"] == 5].groupby("app_name").size()

five_star_negative_percentage = (
    brand_mismatch / five_star_counts
) * 100

print("\nNEGATIVE SENTIMENT AMONG FIVE-STAR REVIEWS:")
print(five_star_negative_percentage.round(2))
# Investigate negative five-star reviews for Claude

claude_mismatch = df[
    (df["app_name"] == "Claude_AI") &
    (df["score"] == 5) &
    (df["sentiment"] == "Negative")
]

print("\nCLAUDE FIVE-STAR NEGATIVE REVIEWS:")
print(claude_mismatch["content"].head(20).to_string(index=False))
# Search for pricing-related complaints in Claude reviews

pricing_keywords = [
    "price", "pricing", "cost", "costly",
    "expensive", "cheap", "cheaper",
    "subscription", "paid version",
    "payment", "monthly plan", "free plan",
    "too expensive","too costly"
]
claude_pricing_reviews = claude_mismatch[
    claude_mismatch["content"].str.contains(
       r"\b(?:" + "|".join(pricing_keywords) + r")\b",
        case=False,
        na=False,
        regex=True
    )
]

print("\nCLAUDE PRICING-RELATED REVIEWS:")
print("Number of matching reviews:", len(claude_pricing_reviews))

print("\nExamples:")
print(claude_pricing_reviews["content"].head(20).to_string(index=False))
# Display complete Claude pricing keyword matches

pd.set_option("display.max_colwidth", None)

print("\nCOMPLETE CLAUDE MATCHED REVIEWS:")
for number, review in enumerate(
    claude_pricing_reviews["content"], start=1
):
    print(f"\nReview {number}: {review}")
    # Select 5 five-star negative reviews from each brand

print("\nMANUAL VALIDATION SAMPLE BY BRAND:")

for brand, group in mismatch.groupby("app_name"):
    sample = group.sample(n=min(5, len(group)), random_state=42)

    print(f"\n===== {brand} =====")

    for number, review in enumerate(sample["content"], start=1):
        print(f"{number}. {review}")