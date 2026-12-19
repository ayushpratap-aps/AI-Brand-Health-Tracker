import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed"
    / "random_validation_sample.csv"
)

df = pd.read_csv(file_path)

review = (
    "chat gpt is very good and useful app for students. "
    "It provides very useful information . As a student it help "
    "me to make difficult question in easy and readable language."
)

mask = (
    (df["app_name"] == "ChatGPT_OpenAI") &
    (df["content"] == review)
)

if mask.sum() != 1:
    raise ValueError("Could not find exactly one matching review.")

df.loc[mask, "human_sentiment"] = "Positive"

df.to_csv(file_path, index=False)

print("Human label corrected successfully!")
print(df.loc[mask, ["content", "human_sentiment"]].to_string(index=False))