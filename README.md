# AI Brand Health Tracker
### Customer Sentiment and Competitive Analysis

## 1. Project Overview

AI Brand Health Tracker is a data-driven project that analyses customer reviews to understand brand perception, customer satisfaction and areas of improvement.

ChatGPT is selected as the focal brand and compared with three competitors: Claude, Google Gemini and Microsoft Copilot.

The project uses Natural Language Processing (NLP) and sentiment analysis to identify customer opinions, major feedback themes and differences between competing brands.

## 2. Project Objectives

- Analyse customer reviews and understand customer sentiment.
- Classify reviews as positive, negative or neutral.
- Identify major customer feedback themes.
- Compare the focal brand with its competitors.
- Develop an interactive dashboard.
- Provide actionable, data-driven recommendations.

## 3. Selected Brands

- **Focal Brand:** ChatGPT
- **Competitors:** Claude, Google Gemini and Microsoft Copilot.

## 4. Dataset and Source

The project uses the following publicly available dataset:

**Dataset Title:** User Perception of Generative AI in Mobile Applications: Google Play Store Reviews Dataset

**Authors:** Üstün Özen and Fatih Demir

**Source:** Mendeley Data

**DOI:** https://doi.org/10.17632/dnkdxxdpzk.1

The original dataset contains 70,000 English-language Google Play Store reviews across seven AI applications.

For this project, reviews corresponding to the four selected brands were used. After removing one review with missing text, the final dataset contains **39,999 reviews**.

The dataset is not included in this public repository. Please obtain it from the original source and follow its licensing and attribution conditions.

## 5. Technology Stack

- Python
- Pandas and NumPy
- NLTK (VADER Sentiment Analysis)
- Hugging Face Transformers (RoBERTa)
- Scikit-learn
- Matplotlib and Seaborn
- Streamlit (planned dashboard)

## 6. Project Structure

- `data/` – Local dataset and analysis files (not included in this repository).
- `notebooks/` – Python scripts for data cleaning, sentiment analysis, theme analysis and validation.
- `README.md` – Project documentation.
- `requirements.txt` – Python dependencies.

## 7. Current Progress

**Completed / In Progress:**
- Dataset selection and preprocessing.
- Sentiment analysis using VADER.
- Sentiment analysis using a pretrained RoBERTa model.
- Manual validation and comparison of sentiment predictions.
- Keyword-based customer feedback theme analysis.
- Investigation and refinement of response-quality theme detection.

**Pending:**
- Further theme validation and improvement.
- TF-IDF or topic-modelling analysis.
- Interactive Streamlit dashboard.
- Evidence-based business recommendations.
- Final project report and presentation.

## 8. Installation

Clone the repository and install the required dependencies:

```bash
pip install -r requirements.txt
```

## 9. Note

This project is being developed as part of the BSAC WinterLab 2026–27 project programme at MNNIT Allahabad.

The analysis is based on publicly available app reviews and represents the opinions expressed by reviewers, not necessarily the views of all users of these applications.