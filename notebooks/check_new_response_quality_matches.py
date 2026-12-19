import pandas as pd
import re

df = pd.read_csv("data/processed/theme_results.csv")

patterns = [
    "facts wrong",
    "following instructions"
]

for phrase in patterns:
    pattern = r"\b" + re.escape(phrase) + r"\b"

    matches = df[
        df["content"].fillna("").str.contains(
            pattern,
            case=False,
            regex=True
        )
    ]

    print("\n" + "=" * 50)
    print("Phrase:", phrase)
    print("Total matches:", len(matches))

    for _, row in matches.iterrows():
        print("\nBrand:", row["app_name"])
        print("Review:", row["content"])