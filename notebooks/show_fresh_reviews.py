
import pandas as pd

df = pd.read_csv(
    "data/processed/response_quality_fresh_validation_sample.csv"
)

sample = df[
    (df["brand"] == "Copilot")
    & (df["predicted_response_quality"] == False)
]

for _, row in sample.iterrows():
    print("\nReview", row["sample_number"])
    print(row["review_text"])
