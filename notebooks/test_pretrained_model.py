from transformers import pipeline

model_name = "cardiffnlp/twitter-roberta-base-sentiment-latest"

print("Loading pretrained sentiment model...")

sentiment_model = pipeline(
    "sentiment-analysis",
    model=model_name,
    tokenizer=model_name
)

print("\nModel loaded successfully!")

reviews = [
    "This app is amazing and very useful.",
    "This app is terrible and does not work.",
    "The app is okay.",
    "ChatGPT is good, but Gemini is much better.",
    "I love this app but it crashes frequently."
]

print("\nTESTING DIFFERENT CUSTOMER REVIEWS")

for review in reviews:
    result = sentiment_model(review)
    print("\nReview:", review)
    print("Prediction:", result[0]["label"])
    print("Confidence:", round(result[0]["score"], 4))