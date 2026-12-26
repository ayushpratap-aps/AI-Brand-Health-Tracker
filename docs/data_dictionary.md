# AI Brand Health Tracker – Data Dictionary

## Dataset Information

- **Dataset:** Cleaned AI application reviews
- **Number of reviews:** 39,999
- **Number of columns:** 9
- **Brands:** ChatGPT, Google Gemini, Claude, Microsoft Copilot
- **Source:** Mendeley Data – User Perception of Generative AI in Mobile Applications: Google Play Store Reviews Dataset

## Column Descriptions

| Column | Data Type | Description |
|---|---|---|
| app_name | String | Name of the AI application being reviewed. |
| content | String | Cleaned review text used for analysis. |
| raw_text | String | Original review text retained for reference. |
| score | Integer | Star rating given by the reviewer. |
| thumbs_up_count | Integer | Number of helpful votes received by the review. |
| at_utc | String | Review timestamp recorded in UTC format. |
| scrape_lang | String | Language recorded during data collection. |
| scrape_country | String | Country recorded during data collection. |
| review_id | String | Unique identifier assigned to a review. |

## Data Preparation

- Selected four AI applications for competitive analysis.
- Removed empty reviews.
- Checked and removed duplicate review IDs; identical review text may still appear because different reviews can contain the same text.
- Retained English-language reviews from the United States for the four selected brands.
- Cleaned review text while retaining the original text in `raw_text`.
- Prepared the dataset for sentiment analysis, theme extraction and competitor benchmarking.

## Important Notes

- `score` represents the reviewer's star rating, not the sentiment model's prediction.
- `content` is used for text analysis, while `raw_text` preserves the original review.
- `at_utc` is stored as a string in this dataset.
- The dataset represents available Google Play Store reviews, not every user's opinion.