

import pandas as pd
import re

df = pd.read_csv("data/processed/theme_results.csv")

patterns = {
    "facts wrong": r"\bfacts?\s+wrong\b",
    "following instructions": r"\bfollowing instructions\b",
    "translation poor/bad": r"\btranslation\b.{0,30}\b(poor|bad|wrong)\b",
    "poor/bad translation": r"\b(poor|bad|wrong)\b.{0,30}\btranslation\b",
    "translation incorrect": r"\b(incorrect|inaccurate)\s+translation\b",
    "translation errors": r"\btranslation errors?\b",
}

for name, pattern in patterns.items():
    matches = df[
        df["content"].fillna("").str.contains(
            pattern,
            case=False,
            regex=True
        )
    ]

    print("\n" + "=" * 55)
    print("Pattern:", name)
    print("Matching reviews:", len(matches))

    for review in matches["content"].head(5):
        print("-", review)
