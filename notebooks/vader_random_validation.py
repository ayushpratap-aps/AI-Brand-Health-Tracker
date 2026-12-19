
import pandas as pd
from pathlib import Path
from nltk.sentiment import SentimentIntensityAnalyzer

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed"
    / "random_validation_sample.csv"
)

df = pd.read_csv(file_path)

print("Random validation sample loaded:", df.shape)

sia = SentimentIntensityAnalyzer()

def classify_sentiment(review):
    score = sia.polarity_scores(str(review))["compound"]

    if score >= 0.05:
        return "Positive"
    elif score <= -0.05:
        return "Negative"
    else:
        return "Neutral"

df["vader_sentiment"] = df["content"].apply(classify_sentiment)

output_file = (
    project_folder / "data" / "processed"
    / "vader_random_validation.csv"
)

df.to_csv(output_file, index=False)

print("\nVADER predictions completed!")
print("\nPrediction distribution:")
print(df["vader_sentiment"].value_counts())

print("\nSaved:", output_file)
