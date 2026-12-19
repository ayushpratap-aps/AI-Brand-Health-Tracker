
import pandas as pd
from pathlib import Path
from transformers import pipeline

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed"
    / "random_validation_sample.csv"
)

df = pd.read_csv(file_path)

print("Random validation sample loaded:", df.shape)

model_name = "cardiffnlp/twitter-roberta-base-sentiment-latest"

sentiment_model = pipeline(
    "sentiment-analysis",
    model=model_name,
    tokenizer=model_name
)

print("\nRoBERTa model loaded!")

predictions = sentiment_model(
    df["content"].fillna("").tolist(),
    batch_size=8
)

df["roberta_sentiment"] = [
    prediction["label"].capitalize()
    for prediction in predictions
]

df["roberta_confidence"] = [
    prediction["score"]
    for prediction in predictions
]

output_file = (
    project_folder / "data" / "processed"
    / "roberta_random_validation.csv"
)

df.to_csv(output_file, index=False)

print("\nRoBERTa predictions completed!")

print("\nPrediction distribution:")
print(df["roberta_sentiment"].value_counts())

print("\nSaved:", output_file)
