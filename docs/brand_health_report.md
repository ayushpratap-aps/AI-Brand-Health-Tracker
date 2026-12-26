# AI Brand Health Tracker: Brand Health Report

**Project:** AI Brand Health Tracker  
**Focal brand:** ChatGPT (OpenAI)  
**Competitors:** Google Gemini, Claude, and Microsoft Copilot  
**Review source:** Üstün Özen and Fatih Demir, *User Perception of Generative AI in Mobile Applications: Google Play Store Reviews Dataset*, Mendeley Data, DOI: [10.17632/dnkdxxdpzk.1](https://doi.org/10.17632/dnkdxxdpzk.1)

## 1. Executive Summary

This project analyses public Google Play Store reviews to assess ChatGPT's customer-perceived brand health and compare it with Google Gemini, Claude, and Microsoft Copilot. The analysis combines sentiment classification, keyword-based theme identification, competitor benchmarking, manual validation, and an interactive Streamlit dashboard.

In the selected dataset, ChatGPT has **76.59% positive sentiment** and **5.92% negative sentiment**. Its positive sentiment is above the three-competitor average of **74.21%**, while its negative sentiment is below the competitor average of **8.61%**. This suggests a favourable overall review sentiment in this dataset. However, negative reviews still identify areas that merit investigation, especially response quality and features/functionality.

These results describe the reviews analysed; they should not be interpreted as a measure of every user's opinion or as proof of product quality.

## 2. Objective and Scope

The objectives are to:

- Measure the sentiment expressed in reviews of ChatGPT.
- Compare ChatGPT's review sentiment with three competing AI applications.
- Identify recurring topics in customer feedback.
- Evaluate two sentiment approaches using a manually labelled sample.
- Translate the findings into practical, evidence-informed recommendations.

ChatGPT is the focal brand. Google Gemini, Claude, and Microsoft Copilot are the competitor brands.

## 3. Data Source and Preparation

The project uses the Mendeley Data dataset *User Perception of Generative AI in Mobile Applications: Google Play Store Reviews Dataset*, by Üstün Özen and Fatih Demir.

The source data contained 70,000 records across seven applications. The project selected the four applications in scope and retained English-language, US-market reviews. After cleaning, the analysis dataset contained **39,999 reviews**:

| Brand | Reviews |
|---|---:|
| ChatGPT (OpenAI) | 10,000 |
| Google Gemini | 10,000 |
| Microsoft Copilot | 10,000 |
| Claude | 9,999 |
| **Total** | **39,999** |

The cleaned data retains review text and a copy of the original text, star rating, thumbs-up count, review timestamp, language, country, brand/application name, and review identifier. Empty review text and duplicate review identifiers were checked during preparation.

The review timestamps in the analysed data range from **21 November 2024 to 22 November 2025**. Monthly sentiment trends are shown in the dashboard.

## 4. Methodology

### 4.1 Sentiment analysis

Two approaches were used:

- **VADER:** a lexicon- and rule-based sentiment tool suitable for short English text.
- **RoBERTa:** a pretrained transformer language model that uses contextual information to classify sentiment.

Reviews are grouped into Positive, Neutral, and Negative sentiment. The dashboard presents sentiment distributions by brand and monthly trends.

### 4.2 Model validation

A manually labelled validation sample of 87 clearly labelled reviews was used to compare the models. Reviews labelled Mixed or Unclear were not included in this three-class metric calculation.

| Metric | VADER | RoBERTa |
|---|---:|---:|
| Accuracy | 0.79 | 0.90 |
| Macro F1 | 0.55 | 0.74 |
| Weighted F1 | 0.83 | 0.91 |

Class-wise F1 scores:

| Sentiment | VADER F1 | RoBERTa F1 | Support |
|---|---:|---:|---:|
| Positive | 0.88 | 0.94 | 72 |
| Neutral | 0.14 | 0.40 | 2 |
| Negative | 0.64 | 0.88 | 13 |

RoBERTa performed better on this validation sample overall. The neutral class has only two manually labelled examples, so its precision, recall, and F1 are highly uncertain. The validation sample is small and should not be treated as a definitive estimate of performance on all reviews.

### 4.3 Theme analysis

Six keyword-based themes were identified:

1. Response Quality
2. Pricing and Free Limits
3. Speed and Performance
4. Reliability and Bugs
5. User Experience
6. Features and Functionality

A review may match more than one theme. A keyword match indicates that a topic is mentioned; it does not prove that a product defect exists, and it does not necessarily mean the review is negative. Negative-theme counts below are calculated only among reviews classified as Negative.

## 5. Overall Sentiment Findings

| Brand | Positive | Neutral | Negative |
|---|---:|---:|---:|
| ChatGPT | 76.59% | 17.49% | 5.92% |
| Claude | 70.57% | 14.84% | 14.59% |
| Google Gemini | 74.43% | 19.73% | 5.84% |
| Microsoft Copilot | 77.64% | 16.97% | 5.39% |
| **Competitor average** | **74.21%** | — | **8.61%** |

ChatGPT's positive sentiment is 2.38 percentage points above the competitor average. Its negative sentiment is 2.69 percentage points below the competitor average. Copilot has the highest positive sentiment among the four brands in this dataset, while Claude has the highest negative sentiment.

These are percentages of classified reviews, not customer satisfaction survey scores. The competitor averages are unweighted averages of the three competitor brand percentages.

## 6. Negative Feedback Themes

The following table shows the number of negative reviews matching each theme. Theme matches can overlap, so the counts must not be added together to estimate the number of unique negative reviews.

| Theme | ChatGPT | Claude | Gemini | Copilot |
|---|---:|---:|---:|---:|
| Response Quality | 63 | 116 | 41 | 56 |
| Pricing and Free Limits | 22 | 157 | 8 | 7 |
| Speed and Performance | 16 | 24 | 19 | 14 |
| Reliability and Bugs | 22 | 58 | 25 | 15 |
| User Experience | 3 | 15 | 6 | 5 |
| Features and Functionality | 59 | 118 | 64 | 71 |

For ChatGPT, Response Quality and Features and Functionality are the most frequent negative-review theme matches in this analysis. Pricing and Free Limits and Reliability and Bugs each have 22 matches. Speed and Performance has 16 matches, while User Experience has 3.

Claude has a notably higher number of negative review matches for Pricing and Free Limits in this dataset. Counts are descriptive and should be interpreted alongside each brand's review volume, review content, and the keyword-based nature of the theme rules.

## 7. Prioritised Recommendations for ChatGPT

Priority 1: Investigate response quality
ChatGPT has 63 negative reviews matching Response Quality. Review these comments to identify recurring reports of inaccurate, incomplete, or irrelevant answers. Manually verify examples before treating them as confirmed issues.
- Proposed owner: AI Product/Model team.
- Customer touchpoint: ChatGPT responses and answer quality.
- Suggested measure: Track the number and share of manually confirmed response-quality complaints in new review samples.
Priority 2: Review features and functionality
There are 59 negative review matches for Features and Functionality. Examine requests for missing capabilities, feature limitations, and difficulties using existing features. Separate feature requests from reports of faults.
- Proposed owner: Product team.
- Customer touchpoint: App features and feature-discovery experience.
- Suggested measure: Track recurring feature requests and the share of negative reviews mentioning each validated issue.
Priority 3: Examine pricing and free-plan concerns
There are 22 negative review matches for Pricing and Free Limits. Review comments about subscription costs, usage restrictions, and free-plan limits. Assess whether plan details and limits are communicated clearly.
- Proposed owner: Product/Monetisation team.
- Customer touchpoint: Subscription, upgrade and pricing screens.
- Suggested measure: Monitor negative-review mentions of price, subscription, and usage limits over time.
Priority 4: Investigate reliability reports
There are 22 negative review matches for Reliability and Bugs. Examine reports of crashes, bugs, and technical interruptions, then prioritise issues that affect core app use.
- Proposed owner: Engineering team.
- Customer touchpoint: App stability and everyday usage.
- Suggested measure: Track recurring, manually verified reliability complaints in monthly review samples.
Priority 5: Monitor speed and performance
There are 16 negative review matches for Speed and Performance. Review comments about slow responses or performance problems and check whether these mentions change over time.
- Proposed owner: Infrastructure/Engineering team.
- Customer touchpoint: Response generation and app performance.
- Suggested measure: Monitor the monthly share of negative reviews mentioning speed or performance.

## 8. Dashboard and Project Outputs

The Streamlit dashboard provides:

- Overall sentiment distribution and brand comparison.
- Average star-rating KPI.
- Theme comparison across the four brands.
- Monthly sentiment trends.
- Customer Review Explorer with brand, star-rating, and sentiment filters.
- ChatGPT-focused insights and evidence-informed recommendations.

Supporting project documents include:

- `docs/data_dictionary.md`
- `docs/model_evaluation.md`
- `docs/representative_reviews.md`

## 9. Limitations

- The analysis uses Google Play Store reviews, not feedback from every customer or every channel.
- The selected data is limited to English-language, US-market reviews and may not represent users in other languages or regions.
- Review-platform users are self-selecting; people who post reviews may differ from users who do not.
- The dataset covers a defined historical period and may not reflect current product versions or current customer experiences.
- Sentiment models can misinterpret sarcasm, mixed opinions, context, or domain-specific language.
- The manual validation sample is small, especially for Neutral sentiment, so model metrics have uncertainty.
- Themes are based on keywords, may overlap, and can miss comments expressed using different wording.
- Star ratings are not identical to written sentiment; the two can disagree.
- Public reviews may contain spam, repeated content, or other biases despite cleaning and duplicate checks.
- The analysis identifies associations and recurring mentions; it does not establish the cause of a complaint or verify a technical defect.

## 10. Conclusion

Within the selected 39,999-review dataset, ChatGPT has a favourable sentiment profile compared with the unweighted average of Claude, Gemini, and Copilot. Its positive sentiment is higher and its negative sentiment is lower than the competitor averages. The negative-review theme analysis highlights Response Quality and Features and Functionality as the leading areas to investigate for ChatGPT.

The findings provide a structured view of public review feedback and a starting point for product-improvement discussions. They should be validated with larger, more representative samples and direct investigation before business or product decisions are made.

### Duplicate-Review Robustness Check

A sensitivity analysis was conducted by removing exact duplicate review texts within each brand. The original dataset contained 39,999 reviews, while the text-deduplicated dataset contained 28,040 reviews, a reduction of 11,959 reviews.

After text deduplication, overall positive sentiment decreased from 74.81% to 67.56%, while negative sentiment increased from 7.94% to 11.01%. The largest change occurred for Google Gemini, whose positive sentiment decreased from 74.43% to 57.01%.

The primary dataset retains reviews with unique review IDs rather than automatically removing all identical text. Identical wording may come from different users, so text deduplication is treated as a separate sensitivity analysis. These findings demonstrate that repeated review text can influence brand sentiment comparisons.
