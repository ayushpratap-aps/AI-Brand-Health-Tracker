# AI Brand Health Tracker
### Customer Sentiment and Competitive Analysis

## 1. Project Overview

AI Brand Health Tracker is a data-driven project that analyses customer reviews to understand brand perception, customer satisfaction and areas of improvement.

ChatGPT is selected as the focal brand and compared with three competitors: Claude, Google Gemini and Microsoft Copilot.

The project uses Natural Language Processing (NLP), sentiment analysis and text analysis techniques to identify customer opinions, major feedback themes and differences between competing brands.

An interactive Streamlit dashboard presents the findings and provides data-driven business recommendations.

## 2. Project Objectives

- Analyse customer reviews and understand customer sentiment.
- Classify reviews as positive, negative or neutral.
- Identify major customer feedback themes.
- Compare the focal brand with its competitors.
- Analyse important terms and patterns in customer feedback.
- Develop an interactive dashboard.
- Provide actionable, data-driven recommendations.

## 3. Selected Brands

- **Focal Brand:** ChatGPT (OpenAI)
- **Competitors:** Claude, Google Gemini and Microsoft Copilot.

## 4. Dataset and Source

The project uses the following publicly available dataset:

**Dataset Title:** User Perception of Generative AI in Mobile Applications: Google Play Store Reviews Dataset

**Source:** Mendeley Data

**Authors:** Üstün Özen and Fatih Demir

**DOI:** https://doi.org/10.17632/dnkdxxdpzk.1

The original dataset contains 70,000 English-language Google Play Store reviews across seven AI applications.

For this project, reviews corresponding to the four selected brands were used. After removing one review with missing text, the final dataset contains **39,999 reviews**.

**License:** Creative Commons Attribution 4.0 International (CC BY 4.0).

**Attribution:** Üstün Özen and Fatih Demir, *User Perception of Generative AI in Mobile Applications: Google Play Store Reviews Dataset*, Mendeley Data. https://doi.org/10.17632/dnkdxxdpzk.1

The dataset is not included in this repository. Please obtain it from the original source and comply with the licence terms when using or redistributing the data.

## 5. Technology Stack

- Python
- Pandas and NumPy
- NLTK (VADER Sentiment Analysis)
- Hugging Face Transformers (RoBERTa)
- Scikit-learn (TF-IDF analysis)
- Matplotlib and Seaborn (data visualisation)
- Streamlit (interactive dashboard)

## 6. Project Methodology

The project follows these major steps:

1. **Data Collection and Selection:** Obtaining publicly available Google Play Store review data and selecting the four brands.
2. **Data Cleaning and Preprocessing:** Preparing review text and removing records with missing review content.
3. **Sentiment Analysis:** Analysing customer sentiment using VADER and a pretrained RoBERTa model.
4. **Sentiment Validation:** Comparing model predictions against a manually reviewed sample.
5. **Theme Analysis:** Identifying customer feedback themes using keyword-based text analysis.
6. **TF-IDF Analysis:** Identifying important terms in reviews for each brand.
7. **Competitive Analysis:** Comparing sentiment and feedback themes across the four brands.
8. **Dashboard Development:** Presenting findings through an interactive Streamlit dashboard.
9. **Business Recommendations:** Developing recommendations based on observed customer feedback patterns.


## 7. Project Structure

- `app.py` – Main Streamlit dashboard application.
- `data/`
  - `processed/` – Processed datasets and analysis evidence:
    - `cleaned_reviews.csv` – Cleaned review dataset.
    - `sentiment_results.csv` – Review-level sentiment results.
    - `theme_results.csv` – Review-level theme analysis results.
    - `brand_comparison.csv` – Aggregated brand comparison.
    - `tfidf_brand_terms.csv` – Important terms identified using TF-IDF.
    - `vader_random_validation.csv` – VADER validation evidence.
    - `roberta_random_validation.csv` – RoBERTa validation evidence.
    - `representative_review_candidates.csv` – Candidate reviews for examples.
  - `raw/` – Original dataset, excluded from GitHub.
- `notebooks/` – Python scripts for data cleaning, analysis, validation and visualisation.
- `docs/` – Data dictionary, model evaluation, representative reviews and brand health report.
- `reports/figures/` – Generated charts and visualisations.
- `requirements.txt` – Python dependencies.
- `README.md` – Project documentation.

## 8. Dashboard Features

The interactive dashboard includes:

- Brand selection and filtering.
- Sentiment distribution visualisation.
- Customer feedback theme comparison.
- Brand comparison table.
- Key insights and business recommendations.
- Dedicated focal-brand analysis for ChatGPT.
- Methodology and limitations information.
- Average star rating KPI.
- Customer Review Explorer with brand, rating and sentiment filters.
- Monthly sentiment trends.

## 9. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/ayushpratap-aps/AI-Brand-Health-Tracker.git
cd AI-Brand-Health-Tracker
```

### Step 2: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Run the dashboard

The processed datasets required by the dashboard are included in the repository.

```bash
python -m streamlit run app.py
```

The dashboard will open in your web browser.

### Note on the original dataset

The original raw dataset is not included in the repository. To reproduce the complete data-processing and analysis workflow, obtain it from the Mendeley Data source listed in Section 4 and follow its licensing and attribution conditions.

## 10. Limitations

- The dataset represents Google Play Store reviews and may not represent the opinions of all users.
- The dataset covers English-language reviews from the United States.
- The RoBERTa model is pretrained on Twitter sentiment data rather than specifically on app reviews.
- Keyword-based theme detection may produce false positives and may miss context, negation and expressions not covered by its keywords.
- Manual validation uses a limited sample and should not be treated as a definitive measure of model performance.
- Duplicate and generic reviews may influence the observed patterns.
**Duplicate-review robustness:** We conducted a sensitivity analysis by removing exact repeated review texts within each brand. This reduced the dataset from 39,999 to 28,040 reviews and changed the overall sentiment distribution. We retained unique review IDs in the primary dataset because identical text may come from different users.

## 11. Project Status

**Development completed:**
- Dataset selection and preprocessing.
- VADER and RoBERTa sentiment analysis.
- Manual sentiment validation.
- Keyword-based customer feedback theme analysis.
- Response-quality theme investigation and validation.
- TF-IDF analysis.
- Competitive brand comparison.
- Static data visualisations.
- Interactive Streamlit dashboard.
- Key insights and business recommendations.
- Dashboard filtering and functionality testing.

**Remaining work:**
- Final presentation preparation.
- Final submission checks.

## 12. Programme Information

This project is being developed as part of the **BSAC WinterLab 2026–27 project programme at MNNIT Allahabad**.

The analysis is based on publicly available app reviews and represents the opinions expressed by reviewers, not necessarily the views of all users of these applications.
