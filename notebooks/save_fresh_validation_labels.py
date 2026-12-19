
import pandas as pd

path = "data/processed/response_quality_fresh_validation_sample.csv"

df = pd.read_csv(path)
df["manual_label"] = df["manual_label"].astype("object")

# ChatGPT - Predicted True
positive_labels = [
    "Relevant",
    "Unclear",
    "Unclear",
    "Relevant",
    "Unclear",
    "Relevant",
    "Relevant",
    "Relevant",
    "Unclear",
    "Relevant"
]

# ChatGPT - Predicted False
negative_labels = [
    "Unclear",
    "Not Relevant",
    "Unclear",
    "Unclear",
    "Unclear",
    "Unclear",
    "Relevant",
    "Unclear",
    "Unclear",
    "Not Relevant"
]

# Save first batch
positive_mask = (
    (df["brand"] == "ChatGPT")
    & (df["predicted_response_quality"] == True)
)

df.loc[positive_mask, "manual_label"] = positive_labels

# Save second batch
negative_mask = (
    (df["brand"] == "ChatGPT")
    & (df["predicted_response_quality"] == False)
)

df.loc[negative_mask, "manual_label"] = negative_labels

# Claude - Predicted False
claude_negative_labels = [
    "Relevant",
    "Unclear",
    "Unclear",
    "Unclear",
    "Unclear",
    "Unclear",
    "Not Relevant",
    "Unclear",
    "Relevant",
    "Not Relevant"
]

claude_negative_mask = (
    (df["brand"] == "Claude")
    & (df["predicted_response_quality"] == False)
)

df.loc[claude_negative_mask, "manual_label"] = claude_negative_labels
# Claude - Predicted True
claude_positive_labels = [
    "Unclear",
    "Unclear",
    "Not Relevant",
    "Relevant",
    "Unclear",
    "Relevant",
    "Not Relevant",
    "Relevant",
    "Not Relevant",
    "Unclear"
]

claude_positive_mask = (
    (df["brand"] == "Claude")
    & (df["predicted_response_quality"] == True)
)

df.loc[claude_positive_mask, "manual_label"] = claude_positive_labels
# Gemini - Predicted True
gemini_positive_labels = [
    "Unclear",
    "Relevant",
    "Relevant",
    "Not Relevant",
    "Unclear",
    "Relevant",
    "Relevant",
    "Not Relevant",
    "Relevant",
    "Unclear"
]

gemini_positive_mask = (
    (df["brand"] == "Gemini")
    & (df["predicted_response_quality"] == True)
)

df.loc[gemini_positive_mask, "manual_label"] = gemini_positive_labels
# Gemini - Predicted False
gemini_negative_labels = [
    "Unclear",
    "Unclear",
    "Unclear",
    "Unclear",
    "Unclear",
    "Unclear",
    "Unclear",
    "Not Relevant",
    "Unclear",
    "Unclear"
]

gemini_negative_mask = (
    (df["brand"] == "Gemini")
    & (df["predicted_response_quality"] == False)
)

df.loc[gemini_negative_mask, "manual_label"] = gemini_negative_labels
# Copilot - Predicted True
copilot_positive_labels = [
    "Relevant",
    "Unclear",
    "Relevant",
    "Relevant",
    "Unclear",
    "Unclear",
    "Relevant",
    "Unclear",
    "Relevant",
    "Relevant"
]

copilot_positive_mask = (
    (df["brand"] == "Copilot")
    & (df["predicted_response_quality"] == True)
)

df.loc[copilot_positive_mask, "manual_label"] = copilot_positive_labels
# Copilot - Predicted False
copilot_negative_labels = [
    "Unclear",
    "Relevant",
    "Relevant",
    "Unclear",
    "Unclear",
    "Unclear",
    "Relevant",
    "Not Relevant",
    "Unclear",
    "Unclear"
]

copilot_negative_mask = (
    (df["brand"] == "Copilot")
    & (df["predicted_response_quality"] == False)
)

df.loc[copilot_negative_mask, "manual_label"] = copilot_negative_labels

# Save CSV
df.to_csv(path, index=False)

print("ChatGPT and Claude batches saved successfully!")

print("\nChatGPT validation labels:")
print(
    df[df["brand"] == "ChatGPT"][
        ["predicted_response_quality", "sample_number", "manual_label"]
    ].to_string(index=False)
)
print("\nClaude validation labels:")
print(
    df[df["brand"] == "Claude"][
        ["predicted_response_quality", "sample_number", "manual_label"]
    ].to_string(index=False)
)
print("\nGemini validation labels:")
print(
    df[df["brand"] == "Gemini"][
        ["predicted_response_quality", "sample_number", "manual_label"]
    ].to_string(index=False)
)
