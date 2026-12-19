import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed" / "cleaned_reviews.csv"
)

df = pd.read_csv(file_path)

print("Cleaned dataset loaded:", df.shape)

sample_df = (
    df.groupby("app_name", group_keys=False)
      .sample(n=25, random_state=42)
)

sample_df["human_sentiment"] = ""

sample_df = sample_df[
    ["app_name", "content", "human_sentiment"]
]

output_file = (
    project_folder / "data" / "processed"
    / "random_validation_sample.csv"
)

sample_df.to_csv(output_file, index=False)

print("\nRandom validation sample created!")
print("Total reviews:", len(sample_df))
print("\nReviews per brand:")
print(sample_df["app_name"].value_counts())
print("\nSaved:", output_file)