
import streamlit as st
import pandas as pd
from pathlib import Path

# -----------------------------------
# PAGE CONFIGURATION
# -----------------------------------

st.set_page_config(
    page_title="AI Brand Health Tracker",
    page_icon="📊",
    layout="wide"
)

# -----------------------------------
# PROJECT PATHS
# -----------------------------------

project_folder = Path(__file__).resolve().parent
data_folder = project_folder / "data" / "processed"

# -----------------------------------
# LOAD DATA
# -----------------------------------

@st.cache_data
def load_data():

    sentiment = pd.read_csv(
        data_folder / "sentiment_results.csv"
    )

    themes = pd.read_csv(
        data_folder / "theme_results.csv"
    )

    return sentiment, themes


try:
    sentiment_df, theme_df = load_data()

except FileNotFoundError as error:
    st.error(f"Required data file not found: {error}")
    st.stop()


# -----------------------------------
# DATA PREPARATION
# -----------------------------------

sentiment_df["review_date"] = pd.to_datetime(
    sentiment_df["at_utc"],
    utc=True,
    errors="coerce"
)

theme_df["review_date"] = pd.to_datetime(
    theme_df["at_utc"],
    utc=True,
    errors="coerce"
)

# Feedback themes used throughout the dashboard

theme_columns = [
    "Response Quality",
    "Pricing and Free Limits",
    "Speed and Performance",
    "Reliability and Bugs",
    "User Experience",
    "Features and Functionality"
]

# Brand display names

brand_names = {
    "ChatGPT_OpenAI": "ChatGPT",
    "Claude_AI": "Claude",
    "Google_Gemini": "Gemini",
    "Microsoft_Copilot": "Microsoft Copilot"
}

# -----------------------------------
# DASHBOARD TITLE
# -----------------------------------

st.title("AI Brand Health Tracker")

st.subheader(
    "Customer Sentiment and Competitive Analysis"
)

st.caption(
    "Comparative analysis of ChatGPT, Claude, Gemini and Microsoft Copilot"
)

st.divider()

# -----------------------------------
# SIDEBAR FILTERS
# -----------------------------------

brands = sorted(sentiment_df["app_name"].dropna().unique())

selected_brand = st.sidebar.selectbox(
    "Select AI Brand",
    ["All Brands"] + brands
)

min_date = sentiment_df["review_date"].min().date()
max_date = sentiment_df["review_date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Handle both date ranges and single-date selections

if isinstance(selected_dates, (tuple, list)):

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates

    elif len(selected_dates) == 1:
        start_date = selected_dates[0]
        end_date = selected_dates[0]

    else:
        start_date = min_date
        end_date = max_date

else:
    start_date = selected_dates
    end_date = selected_dates


# -----------------------------------
# FILTER DATA
# -----------------------------------

# Main dashboard data: selected brand + selected dates

if selected_brand == "All Brands":

    filtered_sentiment = sentiment_df.copy()
    filtered_themes = theme_df.copy()

else:

    filtered_sentiment = sentiment_df[
        sentiment_df["app_name"] == selected_brand
    ].copy()

    filtered_themes = theme_df[
        theme_df["app_name"] == selected_brand
    ].copy()


filtered_sentiment = filtered_sentiment[
    (filtered_sentiment["review_date"].dt.date >= start_date) &
    (filtered_sentiment["review_date"].dt.date <= end_date)
].copy()

filtered_themes = filtered_themes[
    (filtered_themes["review_date"].dt.date >= start_date) &
    (filtered_themes["review_date"].dt.date <= end_date)
].copy()


# Date-only data: all brands, selected dates
# Used for fair competitor comparisons.

date_filtered_sentiment = sentiment_df[
    (sentiment_df["review_date"].dt.date >= start_date) &
    (sentiment_df["review_date"].dt.date <= end_date)
].copy()

date_filtered_themes = theme_df[
    (theme_df["review_date"].dt.date >= start_date) &
    (theme_df["review_date"].dt.date <= end_date)
].copy()


# Stop if the main dashboard has no reviews

if filtered_sentiment.empty:
    st.warning(
        "No reviews found for the selected brand and date range. "
        "Please select a wider date range or another brand."
    )
    st.stop()


# -----------------------------------
# SENTIMENT METRICS
# -----------------------------------

total_reviews = len(filtered_sentiment)

average_rating = filtered_sentiment["score"].mean()

sentiment_counts = (
    filtered_sentiment["sentiment"]
    .value_counts(normalize=True) * 100
)

positive = sentiment_counts.get("Positive", 0)
negative = sentiment_counts.get("Negative", 0)
neutral = sentiment_counts.get("Neutral", 0)


st.subheader("Brand Health Overview")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Reviews",
    f"{total_reviews:,}"
)

col2.metric(
    "Positive Sentiment",
    f"{positive:.2f}%"
)

col3.metric(
    "Negative Sentiment",
    f"{negative:.2f}%"
)

col4.metric(
    "Neutral Sentiment",
    f"{neutral:.2f}%"
)

col5.metric(
    "Average Star Rating",
    f"{average_rating:.2f}/5"
)


st.divider()


# -----------------------------------
# SENTIMENT TRENDS OVER TIME
# -----------------------------------

st.header("Sentiment Trends Over Time")

trend_data = filtered_sentiment.copy()

trend_data = trend_data.dropna(
    subset=["review_date"]
)

trend_data["month"] = (
    trend_data["review_date"].dt.strftime("%Y-%m")
)

monthly_sentiment = pd.crosstab(
    trend_data["month"],
    trend_data["sentiment"],
    normalize="index"
) * 100

monthly_sentiment = monthly_sentiment.reindex(
    columns=["Positive", "Neutral", "Negative"],
    fill_value=0
)

monthly_review_counts = (
    trend_data.groupby("month").size()
)

st.caption(
    "Monthly review counts: " +
    " | ".join(
        f"{month}: {count:,}"
        for month, count in monthly_review_counts.items()
    )
)

st.line_chart(monthly_sentiment)

st.caption(
    "Monthly percentage distribution of positive, neutral, "
    "and negative customer reviews."
)


# -----------------------------------
# SENTIMENT DISTRIBUTION
# -----------------------------------

st.subheader("Sentiment Analysis")

st.caption(
    "Sample sizes: " +
    " | ".join(
        f"{brand_names.get(brand, brand)}: {count:,} reviews"
        for brand, count
        in filtered_sentiment["app_name"].value_counts().items()
    )
)

sentiment_chart = (
    filtered_sentiment.groupby(["app_name", "sentiment"])
    .size()
    .reset_index(name="Reviews")
)

sentiment_chart["Percentage"] = (
    sentiment_chart.groupby("app_name")["Reviews"]
    .transform(lambda x: x / x.sum() * 100)
)

sentiment_chart["Brand"] = (
    sentiment_chart["app_name"].map(brand_names)
)

st.bar_chart(
    sentiment_chart,
    x="Brand",
    y="Percentage",
    color="sentiment",
    stack=False,
    width="stretch"
)

st.divider()


# -----------------------------------
# CUSTOMER EXPERIENCE THEMES
# -----------------------------------

st.subheader("Customer Experience Analysis")

theme_percentages = (
    filtered_themes.groupby("app_name")[theme_columns].mean() * 100
)

theme_percentages = theme_percentages.rename(
    index=brand_names
)

theme_sample_sizes = (
    filtered_themes.groupby("app_name").size()
)

st.caption(
    "Sample sizes: " +
    " | ".join(
        f"{brand_names.get(brand, brand)}: {count:,} reviews"
        for brand, count in theme_sample_sizes.items()
    )
)

st.bar_chart(
    theme_percentages,
    stack=False,
    height=450,
    width="stretch"
)

st.caption(
    "Theme percentages represent the share of reviews matched by "
    "keyword-based theme analysis. A review may match more than one theme."
)

st.divider()


# -----------------------------------
# DYNAMIC COMPETITOR COMPARISON
# -----------------------------------

st.header("Key Insights & Business Recommendations")

# Require all four brands for a fair comparison.

available_brands = set(
    date_filtered_sentiment["app_name"].unique()
)

missing_brands = set(brands) - available_brands

if missing_brands:

    missing_names = [
        brand_names.get(brand, brand)
        for brand in sorted(missing_brands)
    ]

    st.warning(
        "A fair four-brand comparison is not possible for this date range. "
        "Reviews are missing for: "
        + ", ".join(missing_names)
        + ". Please select a wider date range."
    )

    st.stop()


# Calculate comparison metrics using selected dates only.

comparison_rows = []

for brand, brand_reviews in date_filtered_sentiment.groupby("app_name"):

    sentiment_percent = (
        brand_reviews["sentiment"].value_counts(normalize=True) * 100
    )

    row = {
        "app_name": brand,

        "Positive_Sentiment_Percent":
            sentiment_percent.get("Positive", 0),

        "Negative_Sentiment_Percent":
            sentiment_percent.get("Negative", 0),

        "Neutral_Sentiment_Percent":
            sentiment_percent.get("Neutral", 0)
    }

    brand_themes = date_filtered_themes[
        date_filtered_themes["app_name"] == brand
    ]

    for theme in theme_columns:

        if len(brand_themes) > 0:

            row[f"{theme}_Percent"] = (
                brand_themes[theme]
                .fillna(False)
                .astype(bool)
                .mean() * 100
            )

        else:
            row[f"{theme}_Percent"] = 0

    comparison_rows.append(row)


dynamic_comparison_df = pd.DataFrame(
    comparison_rows
)

chatgpt_data = dynamic_comparison_df[
    dynamic_comparison_df["app_name"] == "ChatGPT_OpenAI"
].iloc[0]

competitor_data = dynamic_comparison_df[
    dynamic_comparison_df["app_name"] != "ChatGPT_OpenAI"
]

competitor_positive_avg = (
    competitor_data["Positive_Sentiment_Percent"].mean()
)

competitor_negative_avg = (
    competitor_data["Negative_Sentiment_Percent"].mean()
)

competitor_theme_avg = {
    theme: competitor_data[f"{theme}_Percent"].mean()
    for theme in theme_columns
}


# -----------------------------------
# NEGATIVE THEME COUNTS
# -----------------------------------

chatgpt_negative_counts = {}

for theme in theme_columns:

    chatgpt_negative_counts[theme] = len(
        date_filtered_themes[
            (date_filtered_themes["app_name"] == "ChatGPT_OpenAI") &
            (date_filtered_themes["sentiment"] == "Negative") &
            (date_filtered_themes[theme] == True)
        ]
    )


# -----------------------------------
# CHATGPT NEGATIVE FEEDBACK SUMMARY
# -----------------------------------

negative_theme_summary = pd.DataFrame({

    "Theme": theme_columns,

    "ChatGPT Negative Matches": [
        chatgpt_negative_counts[theme]
        for theme in theme_columns
    ]

})

negative_theme_summary = negative_theme_summary.sort_values(
    by="ChatGPT Negative Matches",
    ascending=False
)

st.subheader("ChatGPT Negative Feedback by Theme")

st.dataframe(
    negative_theme_summary,
    hide_index=True
)


# -----------------------------------
# EVIDENCE-BASED INSIGHTS
# -----------------------------------

st.subheader("ChatGPT: Evidence-Based Insights")

st.markdown(
    f"""
    - **Positive sentiment:** ChatGPT received
      {chatgpt_data['Positive_Sentiment_Percent']:.2f}% positive sentiment,
      compared with the competitor average of
      {competitor_positive_avg:.2f}%.

    - **Negative sentiment:** ChatGPT recorded
      {chatgpt_data['Negative_Sentiment_Percent']:.2f}% negative sentiment,
      compared with the competitor average of
      {competitor_negative_avg:.2f}%.

    - **Response Quality:** ChatGPT
      {chatgpt_data['Response Quality_Percent']:.2f}%,
      compared with competitor average
      {competitor_theme_avg['Response Quality']:.2f}%.

    - **Pricing and Free Limits:** ChatGPT
      {chatgpt_data['Pricing and Free Limits_Percent']:.2f}%,
      compared with competitor average
      {competitor_theme_avg['Pricing and Free Limits']:.2f}%.

    - **Speed and Performance:** ChatGPT
      {chatgpt_data['Speed and Performance_Percent']:.2f}%,
      compared with competitor average
      {competitor_theme_avg['Speed and Performance']:.2f}%.

    - **Reliability and Bugs:** ChatGPT
      {chatgpt_data['Reliability and Bugs_Percent']:.2f}%,
      compared with competitor average
      {competitor_theme_avg['Reliability and Bugs']:.2f}%.

    - **User Experience:** ChatGPT
      {chatgpt_data['User Experience_Percent']:.2f}%,
      compared with competitor average
      {competitor_theme_avg['User Experience']:.2f}%.

    - **Features and Functionality:** ChatGPT
      {chatgpt_data['Features and Functionality_Percent']:.2f}%,
      compared with competitor average
      {competitor_theme_avg['Features and Functionality']:.2f}%.
    """
)


# -----------------------------------
# RECOMMENDED BUSINESS ACTIONS
# -----------------------------------

st.subheader("Recommended Business Actions")

st.markdown(
    f"""
    **1. Investigate response quality — {chatgpt_negative_counts['Response Quality']} negative review matches**

    Examine complaints about inaccurate, incomplete or irrelevant
    answers and prioritise issues confirmed through manual review.

    **2. Improve features and functionality — {chatgpt_negative_counts['Features and Functionality']} negative review matches**

    Investigate missing features, feature limitations and user requests.

    **3. Review pricing and free limits — {chatgpt_negative_counts['Pricing and Free Limits']} negative review matches**

    Examine complaints about subscription costs, usage restrictions
    and free-plan limitations.

    **4. Strengthen reliability — {chatgpt_negative_counts['Reliability and Bugs']} negative review matches**

    Investigate recurring reports of crashes, bugs and technical issues.

    **5. Monitor speed and performance — {chatgpt_negative_counts['Speed and Performance']} negative review matches**

    Examine reports of slow responses and performance problems.

    **Overall sentiment:** ChatGPT has
    {chatgpt_data['Positive_Sentiment_Percent']:.2f}% positive sentiment.
    Continue monitoring customer feedback to maintain positive experiences.
    """
)

st.caption(
    "Evidence note: Counts represent negative reviews matching each "
    "keyword-based theme. Themes may overlap, and matches do not "
    "automatically confirm actual product defects."
)


# -----------------------------------
# FOCAL BRAND DEEP DIVE
# -----------------------------------

st.divider()

st.header("Focal Brand Deep Dive: ChatGPT")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Positive Sentiment",
    f"{chatgpt_data['Positive_Sentiment_Percent']:.2f}%",

    f"{chatgpt_data['Positive_Sentiment_Percent'] - competitor_positive_avg:+.2f} pp",

    help="Difference compared with the average of the three competitors."
)

col2.metric(
    "Negative Sentiment",
    f"{chatgpt_data['Negative_Sentiment_Percent']:.2f}%",

    f"{chatgpt_data['Negative_Sentiment_Percent'] - competitor_negative_avg:+.2f} pp",

    delta_color="inverse",

    help="Difference compared with the average of the three competitors."
)

col3.metric(
    "Response Quality Theme",
    f"{chatgpt_data['Response Quality_Percent']:.2f}%"
)


st.subheader("ChatGPT Customer Experience Themes")

chatgpt_themes = pd.DataFrame({

    "Theme": theme_columns,

    "Review Match Percentage": [
        chatgpt_data[f"{theme}_Percent"]
        for theme in theme_columns
    ]

})

st.bar_chart(
    chatgpt_themes,
    x="Theme",
    y="Review Match Percentage",
    horizontal=True,
    width="stretch"
)

st.caption(
    "Theme percentages show the proportion of ChatGPT reviews "
    "matched by the keyword-based theme analysis. Themes can overlap."
)


st.subheader("Focal Brand Interpretation")

st.markdown(
    f"""
    - ChatGPT has **{chatgpt_data['Positive_Sentiment_Percent']:.2f}%**
      positive sentiment.

    - Its positive sentiment is
      **{chatgpt_data['Positive_Sentiment_Percent'] - competitor_positive_avg:+.2f} percentage points**
      compared with the average of the three competing brands.

    - Its negative sentiment is
      **{chatgpt_data['Negative_Sentiment_Percent']:.2f}%**.

    - The Response Quality theme matches
      **{chatgpt_data['Response Quality_Percent']:.2f}%**
      of ChatGPT reviews.
    """
)


# -----------------------------------
# COMPETITIVE BRAND COMPARISON TABLE
# -----------------------------------

st.subheader("Competitive Brand Comparison")

display_df = dynamic_comparison_df.copy()

display_df = display_df.rename(columns={

    "app_name": "Brand",

    "Negative_Sentiment_Percent": "Negative Sentiment (%)",

    "Neutral_Sentiment_Percent": "Neutral Sentiment (%)",

    "Positive_Sentiment_Percent": "Positive Sentiment (%)",

    "Response Quality_Percent": "Response Quality (%)",

    "Pricing and Free Limits_Percent": "Pricing and Free Limits (%)",

    "Speed and Performance_Percent": "Speed and Performance (%)",

    "Reliability and Bugs_Percent": "Reliability and Bugs (%)",

    "User Experience_Percent": "User Experience (%)",

    "Features and Functionality_Percent": "Features and Functionality (%)"

})

display_df["Brand"] = display_df["Brand"].replace({
    "ChatGPT_OpenAI": "ChatGPT",
    "Claude_AI": "Claude",
    "Google_Gemini": "Gemini",
    "Microsoft_Copilot": "Microsoft Copilot"
})

st.caption(
    "All four brands are shown for comparison. Metrics use the selected date range."
)

st.dataframe(
    display_df.round(2),
    hide_index=True,
    width="stretch"
)


# -----------------------------------
# CUSTOMER REVIEW EXPLORER
# -----------------------------------

st.divider()

st.header("Customer Review Explorer")

review_brand = st.selectbox(
    "Select Brand for Reviews",
    ["All Brands"] + brands
)

review_data = sentiment_df.copy()

# Apply date filter

review_data = review_data[
    (review_data["review_date"].dt.date >= start_date) &
    (review_data["review_date"].dt.date <= end_date)
].copy()

# Apply review explorer brand filter

if review_brand != "All Brands":

    review_data = review_data[
        review_data["app_name"] == review_brand
    ]

rating_options = sorted(
    review_data["score"].dropna().unique()
)

selected_ratings = st.multiselect(
    "Filter by Star Rating",
    rating_options,
    default=rating_options
)

review_data = review_data[
    review_data["score"].isin(selected_ratings)
]

sentiment_options = [
    "Positive",
    "Neutral",
    "Negative"
]

selected_sentiments = st.multiselect(
    "Filter by Sentiment",
    sentiment_options,
    default=sentiment_options
)

review_data = review_data[
    review_data["sentiment"].isin(selected_sentiments)
]

st.write(
    f"Reviews found: {len(review_data):,}"
)

st.dataframe(
    review_data[
        ["app_name", "score", "sentiment", "content"]
    ].head(100),
    hide_index=True,
    width="stretch"
)


# -----------------------------------
# METHODOLOGY AND DATA LIMITATIONS
# -----------------------------------

st.divider()

st.header("Research Methodology")

with st.expander("View dataset and analysis methodology"):

    st.subheader("Dataset Information")

    st.markdown("""
    - **Source:** Mendeley Data – User Perception of Generative AI
      in Mobile Applications: Google Play Store Reviews Dataset.
    - **Authors:** Üstün Özen and Fatih Demir.
    - **Dataset size used:** 39,999 reviews.
    - **Brands:** ChatGPT, Claude, Google Gemini and Microsoft Copilot.
    - **Review language:** English.
    - **Review country:** United States.
    - **License:** CC BY 4.0.
    - **DOI:** 10.17632/dnkdxxdpzk.1
    """)

    st.subheader("Analysis Techniques")

    st.markdown("""
    1. **Data preprocessing:** Cleaning and preparing customer reviews.
    2. **Sentiment analysis:** VADER and pretrained RoBERTa.
    3. **Theme analysis:** Keyword-based identification of customer
       experience themes.
    4. **TF-IDF analysis:** Identifying important terms in reviews.
    5. **Competitive analysis:** Comparing sentiment and customer
       experience themes across four brands.
    """)

    st.subheader("Research Limitations")

    st.markdown("""
    - Reviews represent Google Play users in the United States,
      not all users worldwide.
    - Keyword-based theme detection may produce false matches
      and can miss context or negation.
    - Sentiment models may misinterpret sarcasm, mixed opinions
      and domain-specific language.
    - Results describe the collected reviews and should not be
      treated as a complete measure of overall brand quality.
    - Multiple reviews may contain identical text.
    """)


# -----------------------------------
# FOOTER
# -----------------------------------

st.caption(
    "AI Brand Health Tracker | Research and analysis project"
)
