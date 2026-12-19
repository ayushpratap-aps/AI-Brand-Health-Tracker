import re

response_quality_keywords = [
    "accurate",
    "accuracy",
    "wrong answer",
    "incorrect",
    "helpful",
    "answer",
    "response",
    "understand",
    "intelligent",
    "free-flowing",
    "generating ideas",
    "helps me",
    "helped me"
]
import pandas as pd

path = "data/processed/response_quality_fresh_validation_sample.csv"
df = pd.read_csv(path)

clear = df[df["manual_label"].isin(["Relevant", "Not Relevant"])].copy()

errors = clear[
    (clear["predicted_response_quality"] == True)
    != (clear["manual_label"] == "Relevant")
]

for i, row in errors.iterrows():
    print("\n" + "=" * 60)
    print("Brand:", row["brand"])
    print("Predicted:", row["predicted_response_quality"])
    print("Human label:", row["manual_label"])
    print("Review:", row["review_text"])

    matched_keywords = [
        keyword
        for keyword in response_quality_keywords
        if re.search(
            r"\b" + re.escape(keyword) + r"\b",
            str(row["review_text"]).lower()
        )
    ]

    print("Matched keywords:", matched_keywords)