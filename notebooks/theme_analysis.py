
import re

def make_theme_pattern(keywords):
    return r"\b(?:" + "|".join(
        re.escape(keyword) for keyword in keywords
    ) + r")\b"
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parent.parent

file_path = (
    project_folder / "data" / "processed"
    / "sentiment_results.csv"
)

df = pd.read_csv(file_path)

print("Sentiment dataset loaded successfully!")
print("Dataset shape:", df.shape)

# Define our first set of customer themes
themes = {
    "Response Quality": [
    "accurate",
    "accuracy",
    "wrong answer",
    "incorrect",
    "helpful",
    "answer",
    "response",
    "understand",
    "generating ideas",
    "facts wrong",
"following instructions",
],

    "Pricing and Free Limits": [
        "price", "pricing", "expensive",
        "cheap", "subscription", "paid",
        "free plan","free version","free trial", "cost", "pro plan"
    ],

    "Speed and Performance": [
        "fast", "slow", "quick", "speed",
        "lag", "loading", "performance"
    ],
    "Reliability and Bugs": [
    "server connection",
"server down",
"failed to connect",
"unable to connect",
"app keeps freezing",
"app keeps crashing",
"not responding",
"failed to upload",
"upload failed",
"chat history disappeared","crash", "crashes", "crashed", "crashing",
    "bug", "bugs", "buggy",
   "server error",
"server errors",
"maintenance error",
"maintenance errors",
"capacity error",
"capacity errors",
"overload error",
"overload errors",
"unexpected error",
"unexpected errors",
"network error",
"network errors",
"connection error",
"connection errors",
"login error",
"login errors",
"sign in error",
"sign-in error",
"failed to load",
"unable to load",
"something went wrong" ,
    "not working", "doesn't work",
    "stopped working", "keeps stopping",
     "hanging",
    "login problem", "login error",
    "network error", "connection error",
    "failed to load", "unable to load",
    "something went wrong"
],
    "User Experience": [
        "interface", "design", "easy to use",
        "difficult to use", "navigation",
        "user friendly", "layout"
    ],

    "Features and Functionality": [
        "voice", "image", "picture",
        "feature", "upload", "download",
        "file", "search"
    ]

}
print("\nINVESTIGATING GENERAL ISSUE/PROBLEM REVIEWS:")

broad_matches = df[
    df["content"].str.contains(
       r"\b(?:issue|problem)\b",
        case=False,
        na=False,
        regex=True
    )
]

print("Total matching reviews:", len(broad_matches))



for number, review in enumerate(
    broad_matches["content"].sample(
        n=min(10, len(broad_matches)),
        random_state=42
    ),
    start=1
):
    print(f"\nReview {number}:")
    print(review)

# Count reviews matching each theme
for theme, keywords in themes.items():
    pattern = make_theme_pattern(keywords)

    df[theme] = df["content"].str.contains(
        pattern,
        case=False,
        na=False,
        regex=True
    )
 # Identify reviews that explicitly say there are no bugs
no_bugs_pattern = r"\b(?:no|without|zero)\s+bugs?\b"

no_bugs = df["content"].str.contains(
    no_bugs_pattern,
    case=False,
    na=False,
    regex=True
)

 # Exclude reviews explicitly saying there are no bugs
no_bugs_pattern = r"\b(?:no|without|zero)\s+bugs?\b"

no_bugs = df["content"].str.contains(
    no_bugs_pattern,
    case=False,
    na=False,
    regex=True
)

# Exclude non-technical use of the word "bug"
non_technical_bug_pattern = r"\bbug you with\b"

non_technical_bug = df["content"].str.contains(
    non_technical_bug_pattern,
    case=False,
    na=False,
    regex=True
)

# Apply exclusions
df["Reliability and Bugs"] = (
    df["Reliability and Bugs"]
    & ~no_bugs
    & ~non_technical_bug
)

print("\nTHEME ANALYSIS COMPLETED!")
print("\nSAMPLE PRICING-RELATED REVIEWS:")

pricing_reviews = df[
    df["Pricing and Free Limits"] == True
]

print(
    pricing_reviews[
        ["app_name", "content", "sentiment"]
    ].sample(n=5, random_state=42).to_string(index=False)
)

print("\nTheme frequency across all brands:")
print("\nTHEME FREQUENCY BY BRAND:")

for theme in themes:
    print(f"\n{theme}")
    print(
        df.groupby("app_name")[theme]
        .sum()
        .sort_values(ascending=False)
)
print("\nTHEME PERCENTAGE BY BRAND:")

for theme in themes:
    print(f"\n{theme}")
    print(
        (df.groupby("app_name")[theme].mean() * 100)
        .round(2)
        .sort_values(ascending=False)
    )
print("\nNEGATIVE THEME PERCENTAGE BY BRAND:")

for theme in themes:
    print(f"\n{theme}")

    negative_theme = (
        df[theme] & (df["sentiment"] == "Negative")
    )

    print(
        (negative_theme.groupby(df["app_name"]).mean() * 100)
        .round(2)
        .sort_values(ascending=False)
    )
print("\nCLAUDE NEGATIVE RELIABILITY REVIEWS:")

claude_reliability = df[
    (df["app_name"] == "Claude_AI") &
    (df["Reliability and Bugs"] == True) &
    (df["sentiment"] == "Negative")
]
print("\nRANDOM RELIABILITY AUDIT SAMPLE:")

reliability_sample = df[df["Reliability and Bugs"]].sample(
    n=10,
    random_state=21
)

for number, review in enumerate(
    reliability_sample["content"],
    start=1
):
    print(f"\nReview {number}:")
    print(review)
print("\nCHECKING RELIABILITY MATCHING:")

test_review = (
    "no option to add style in app, not able to change model, "
    "no extended thinking toggle like web version. this is worst app"
)

print(
    "Does this review match Reliability?",
    pd.Series([test_review]).str.contains(
        make_theme_pattern(themes["Reliability and Bugs"]),
        case=False,
        na=False,
        regex=True
    ).iloc[0]
)

print("Total matching reviews:", len(claude_reliability))
print("\nMANUAL RESPONSE QUALITY THEME AUDIT:")

quality_matches = df[
    df["Response Quality"]
]

for brand, group in quality_matches.groupby("app_name"):
    sample = group.sample(
        n=min(10, len(group)),
        random_state=42
)

    print(f"\n===== {brand} =====")

    for number, review in enumerate(sample["content"], start=1):
        print(f"\n{number}. {review}")


reliability_matches = df[
    df["Reliability and Bugs"]
]

for brand, group in reliability_matches.groupby("app_name"):
    sample = group.sample(
        n=min(10, len(group)),
        random_state=42
    )

    print(f"\n===== {brand} =====")

    for number, review in enumerate(sample["content"], start=1):
        print(f"\n{number}. {review}")


for number, review in enumerate(
    claude_reliability["content"].sample(
        n=min(10, len(claude_reliability)),
        random_state=42
    ),
    start=1
):
    print(f"\nReview {number}:")
    print(review)
for theme in themes:
    print(theme, ":", df[theme].sum())

# Save the results
output_file = (
    project_folder / "data" / "processed"
    / "theme_results.csv"
)

df.to_csv(output_file, index=False)

print("\nTheme results saved successfully!")
print("Saved location:", output_file)
