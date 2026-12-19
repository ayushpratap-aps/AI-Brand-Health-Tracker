
import pandas as pd

file_path = "data/processed/response_quality_negative_validation_sample.csv"

df = pd.read_csv(file_path)
df["manual_label"] = df["manual_label"].astype("object")

labels = {
    "ChatGPT": ["Unclear", "Unclear", "Unclear", "Not Relevant", "Unclear",
                "Unclear", "Unclear", "Unclear", "Relevant", "Unclear"],

    "Claude": ["Relevant", "Unclear", "Unclear", "Relevant", "Unclear",
               "Not Relevant", "Unclear", "Unclear", "Unclear", "Unclear"],

    "Gemini": ["Not Relevant", "Unclear", "Unclear", "Unclear", "Unclear",
               "Unclear", "Relevant", "Unclear", "Not Relevant", "Unclear"],

    "Copilot": ["Unclear", "Unclear", "Unclear", "Unclear", "Unclear",
                "Unclear", "Unclear", "Not Relevant", "Relevant", "Unclear"]
}

for brand, brand_labels in labels.items():
    for sample_number, label in enumerate(brand_labels, start=1):
        mask = (
            (df["brand"] == brand) &
            (df["sample_number"] == sample_number)
        )
        df.loc[mask, "manual_label"] = label

df.to_csv(file_path, index=False)

print("Negative validation labels saved successfully!")

print("\nFinal label counts:")
print(df["manual_label"].value_counts())

print("\nLabels per brand:")
print(pd.crosstab(df["brand"], df["manual_label"]))

print("\nMissing labels:", df["manual_label"].isna().sum())
