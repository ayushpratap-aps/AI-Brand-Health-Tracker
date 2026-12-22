
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Locate project folder
project_folder = Path(__file__).resolve().parent.parent

# Load brand comparison results
file_path = (
    project_folder
    / "data"
    / "processed"
    / "brand_comparison.csv"
)

df = pd.read_csv(file_path)

# Set brand names as index
df = df.set_index("app_name")
df.index = [
    "ChatGPT" if name == "ChatGPT_OpenAI"
    else "Claude" if name == "Claude_AI"
    else "Gemini" if name == "Google_Gemini"
    else "Microsoft Copilot" if name == "Microsoft_Copilot"
    else name
    for name in df.index
]

# Create folder for charts
output_folder = project_folder / "reports" / "figures"
output_folder.mkdir(parents=True, exist_ok=True)

# ----------------------------------
# Chart 1: Sentiment comparison
# ----------------------------------

sentiment_columns = [
    "Negative_Sentiment_Percent",
    "Neutral_Sentiment_Percent",
    "Positive_Sentiment_Percent"
]

ax = df[sentiment_columns].plot(
    kind="bar",
    figsize=(12, 7)
)

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.1f%%",
        padding=2,
        fontsize=8
    )

plt.title("Sentiment Comparison Across AI Brands")
plt.xlabel("AI Brands")
plt.ylabel("Percentage of Reviews")
plt.xticks(rotation=15)
plt.legend(["Negative", "Neutral", "Positive"])
plt.tight_layout()

plt.savefig(
    output_folder / "sentiment_comparison.png",
    dpi=300
)

plt.close()

# ----------------------------------
# Chart 2: Customer experience themes
# ----------------------------------

theme_columns = [
    "Response Quality_Percent",
    "Pricing and Free Limits_Percent",
    "Speed and Performance_Percent",
    "Reliability and Bugs_Percent",
    "User Experience_Percent",
    "Features and Functionality_Percent"
]

ax = df[theme_columns].plot(
    kind="bar",
    figsize=(15, 8),
    width=0.8
)

for container in ax.containers:
    ax.bar_label(
        container,
        fmt="%.1f%%",
        padding=2,
        fontsize=7
    )

plt.title("Customer Experience Theme Comparison")
plt.xlabel("AI Brands")
plt.ylabel("Percentage of Reviews")
plt.xticks(rotation=15)
plt.legend(
    [
        "Response Quality",
        "Pricing",
        "Speed",
        "Reliability",
        "User Experience",
        "Features"
    ],
    bbox_to_anchor=(1.02, 1),
    loc="upper left"
)

plt.tight_layout()

plt.savefig(
    output_folder / "theme_comparison.png",
    dpi=300
)

plt.close()

# ----------------------------------
# Chart 3: Positive sentiment
# ----------------------------------

ax = df["Positive_Sentiment_Percent"].sort_values().plot(
    kind="barh",
    figsize=(11, 6)
)

ax.bar_label(
    ax.containers[0],
    fmt="%.2f%%",
    padding=4
)

plt.title("Positive Sentiment by AI Brand")
plt.xlabel("Positive Reviews (%)")
plt.ylabel("AI Brands")
plt.tight_layout()

plt.savefig(
    output_folder / "positive_sentiment_comparison.png",
    dpi=300
)

plt.close()

print("All brand comparison charts created successfully!")
print("Charts saved in:", output_folder)
