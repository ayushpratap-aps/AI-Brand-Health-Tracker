import pandas as pd
from pathlib import Path
from transformers import pipeline

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed" / "validation_sample.csv"
)

df = pd.read_csv(file_path)

clear_labels = ["Positive", "Negative", "Neutral"]

evaluation_df = df[
    df["human_sentiment"].isin(clear_labels)
].copy()

print("Validation reviews loaded:", len(evaluation_df))

model_name = "cardiffnlp/twitter-roberta-base-sentiment-latest"

sentiment_model = pipeline(
    "sentiment-analysis",
    model=model_name,
    tokenizer=model_name
)

print("\nRoBERTa model loaded!")

predictions = sentiment_model(
    evaluation_df["content"].fillna("").tolist(),
    batch_size=8
)

evaluation_df["roberta_sentiment"] = [
    prediction["label"].capitalize()
    for prediction in predictions
]

evaluation_df["roberta_confidence"] = [
    prediction["score"]
    for prediction in predictions
]

output_file = (
    project_folder / "data" / "processed" / "roberta_validation.csv"
)

evaluation_df.to_csv(output_file, index=False)

print("\nRoBERTa predictions completed!")
print("Saved:", output_file)

print("\nPrediction distribution:")
print(evaluation_df["roberta_sentiment"].value_counts())