
import pandas as pd
import re

# Load the complete theme dataset
df = pd.read_csv("data/processed/theme_results.csv")

# Candidate phrases from our error analysis
candidates = [
    "facts wrong",
    "poor translation",
    "following instructions",
    "helps",
    "speak slowly",
    "suggestions",
    "ideas"
]

print("RESPONSE QUALITY CANDIDATE KEYWORD ANALYSIS")
print("=" * 55)

for phrase in candidates:
    pattern = r"\b" + re.escape(phrase) + r"\b"

    matches = df[
        df["content"].fillna("").str.contains(
            pattern,
            case=False,
            regex=True
        )
    ]

    print("\nCandidate:", phrase)
    print("Matching reviews:", len(matches))

    for review in matches["content"].head(3):
        print("-", review)
