import pandas as pd

df = pd.read_csv("data/processed/theme_results.csv")

matches = df[
    df["content"].fillna("").str.contains(
        r"\bfree-flowing\b",
        case=False,
        regex=True
    )
]

print("Total free-flowing matches:", len(matches))

for _, row in matches.sample(
    min(25, len(matches)),
    random_state=42
).iterrows():
    print("\nBrand:", row["app_name"])
    print("Review:", row["content"])