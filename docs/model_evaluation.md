# Model Evaluation: VADER vs RoBERTa

## 1. Objective

The objective of this evaluation is to compare two sentiment analysis approaches:

- **VADER:** A lexicon-based and rule-based sentiment analysis tool.
- **RoBERTa:** A pretrained transformer-based language model that considers contextual information.

Both models were evaluated against manually assigned human sentiment labels.

## 2. Validation Methodology

- Validation data: 87 clearly labelled reviews per model.
- Human labels: Positive, Neutral and Negative.
- Evaluation metrics: Precision, Recall, F1-score and Accuracy.
- Labels such as Mixed and Unclear were excluded from this three-class evaluation.
- Both models were evaluated using their respective saved validation files.

## 3. Overall Results

| Metric | VADER | RoBERTa |
|---|---:|---:|
| Accuracy | 79% | 90% |
| Macro Precision | 0.60 | 0.71 |
| Macro Recall | 0.63 | 0.92 |
| Macro F1-score | 0.55 | 0.74 |
| Weighted F1-score | 0.83 | 0.91 |

## 4. Class-wise F1-scores

| Sentiment | VADER | RoBERTa |
|---|---:|---:|
| Positive | 0.88 | 0.94 |
| Neutral | 0.14 | 0.40 |
| Negative | 0.64 | 0.88 |

## 5. Confusion Matrices

Rows represent actual human labels and columns represent model predictions.

Class order: Positive, Neutral, Negative.

### VADER

| Actual / Predicted | Positive | Neutral | Negative |
|---|---:|---:|---:|
| Positive | 61 | 9 | 2 |
| Neutral | 1 | 1 | 0 |
| Negative | 4 | 2 | 7 |

### RoBERTa

| Actual / Predicted | Positive | Neutral | Negative |
|---|---:|---:|---:|
| Positive | 65 | 6 | 1 |
| Neutral | 0 | 2 | 0 |
| Negative | 2 | 0 | 11 |

## 6. Key Findings

1. RoBERTa achieved higher overall accuracy (90%) than VADER (79%).
2. RoBERTa achieved a higher weighted F1-score (0.91 compared with 0.83).
3. Both models performed better on positive reviews than on neutral reviews.
4. RoBERTa performed better on negative review classification in this validation sample.
5. Neutral classification remains a weakness, particularly for VADER.

## 7. Limitations

- The validation sample contains only 87 clearly labelled reviews per model.
- Only two reviews were labelled Neutral, making neutral-class metrics unreliable.
- Human sentiment labels may contain subjective judgement.
- These results may not represent the performance of the models across the entire dataset of 39,999 reviews.
- A larger and more balanced validation dataset would provide stronger evidence.

## 8. Conclusion

RoBERTa performed better than VADER on the evaluated validation sample, achieving higher accuracy and weighted F1-score. VADER remains useful as a lightweight baseline because it is simple and fast.

Using both approaches provides a useful comparison between rule-based and contextual transformer-based sentiment analysis.

## 9. Validation Files Used

- `data/processed/vader_random_validation.csv`
- `data/processed/roberta_random_validation.csv`