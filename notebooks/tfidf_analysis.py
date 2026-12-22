
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load cleaned reviews
file_path = project_folder / "data" / "processed" / "cleaned_reviews.csv"
df = pd.read_csv(file_path, low_memory=False)

# Prepare review text
df = df.dropna(subset=["content"]).copy()
df["content"] = df["content"].astype(str)

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(
    stop_words="english",
    max_features=5000,
    ngram_range=(1, 2),
    min_df=5,
    max_df=0.85,
    sublinear_tf=True
)

# Convert reviews into TF-IDF numerical features
tfidf_matrix = vectorizer.fit_transform(df["content"])

# Get feature names
terms = vectorizer.get_feature_names_out()

# Calculate average TF-IDF score for each brand
results = []

for brand in sorted(df["app_name"].unique()):

    brand_indices = (df["app_name"] == brand).to_numpy()
    brand_matrix = tfidf_matrix[brand_indices]

    average_scores = brand_matrix.mean(axis=0).A1

    top_indices = average_scores.argsort()[::-1][:15]

    for rank, index in enumerate(top_indices, start=1):

        results.append({
            "brand": brand,
            "rank": rank,
            "term": terms[index],
            "mean_tfidf": average_scores[index]
        })

# Save results
results_df = pd.DataFrame(results)

output_path = (
    project_folder
    / "data"
    / "processed"
    / "tfidf_brand_terms.csv"
)

results_df.to_csv(output_path, index=False)

print("TF-IDF analysis completed successfully!")
print("\nTop terms by brand:")
print(results_df.to_string(index=False))
print("\nSaved results to:", output_path)
