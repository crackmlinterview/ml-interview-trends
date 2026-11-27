---
title: How to answer ML evaluation metrics questions in an interview
description: Precision, recall, F1, ROC AUC, PR AUC, calibration and regression metrics, and how to pick the right one for the problem.
---
# How to answer ML evaluation metrics questions in an interview

Pick the metric from the cost of each error type, not from habit. Accuracy fails on imbalanced data, so use precision, recall, PR AUC or a cost-based metric, and check calibration if you use scores as probabilities.

## What interviewers ask

- Precision vs recall: when do you care about each?
- Why is accuracy misleading on imbalanced data?
- What does ROC AUC mean, and when is PR AUC better?
- How do you choose a classification threshold?
- What is calibration and how do you check it?
- Which regression metric would you use, and why?
- Offline metric improved but the online metric did not. Why?

## A strong answer

Start from the confusion matrix: TP, FP, FN, TN.

```
precision = TP / (TP + FP)      # of predicted positives, how many are right
recall    = TP / (TP + FN)      # of real positives, how many we found
F1        = 2 * P * R / (P + R) # harmonic mean
FPR       = FP / (FP + TN)
```

| Metric | Use when | Watch out |
|---|---|---|
| Accuracy | Balanced classes, equal error costs | Misleading with rare positives |
| Precision | False alarms are costly (spam filter) | Ignores missed positives |
| Recall | Misses are costly (screening) | Ignores false alarms |
| F1 | Need one number balancing both | Hides the tradeoff; ignores TN |
| ROC AUC | Ranking quality across all thresholds | Can look good when positives are very rare |
| PR AUC | Rare positives | Depends on class prevalence |
| Log loss / Brier | Probabilities are used downstream | Log loss punishes confident errors heavily. Brier is bounded and gentler |

**ROC AUC** equals the probability that a random positive is scored above a random negative. It is threshold-free. Precision-recall curves are more informative when positives are rare because precision reacts to false positives directly.

**Thresholds**: models output scores. Choose the threshold on a validation set using the business cost of FP vs FN, or a constraint such as "recall at least X".

**Calibration**: among examples scored 0.8, about 80 percent should be positive. Check with a reliability plot or Brier score. Fix with Platt scaling or isotonic regression on held-out data. A model can rank well (high AUC) and still be badly calibrated.

**Regression**: MAE is robust and in target units. RMSE punishes large errors. R-squared compares against predicting the mean. Use a log-scale error when the target spans orders of magnitude.

**Ranking and recommendation**: precision@k, recall@k, MAP and NDCG, which reward putting relevant items near the top.

**Multi-class**: macro-average treats classes equally, micro-average weights by frequency.

A short implementation:

```python
def prf(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f1
```

## Common mistakes

- Reporting accuracy on a heavily imbalanced problem.
- Tuning the threshold on the test set.
- Confusing precision with recall under pressure. Say the denominator out loud.
- Averaging F1 across classes without saying macro or micro.
- Assuming a high AUC means the probabilities are trustworthy.
- Random splits on time-ordered or user-grouped data, which leaks information.

## Follow-up questions

- How do precision and recall change as you raise the threshold?
- How would you evaluate a model when labels arrive weeks late?
- Why can offline AUC rise while an A/B test shows no gain?
- How do you handle class imbalance: resampling, class weights, or threshold moving?
- How do you get a confidence interval on a metric?

## Practice with real questions

- [Evaluation metrics guide](https://crackmlinterview.com/guides/evaluation-metrics-classification-interview-questions): classification metrics with interview-style follow-ups.
- [Precision and recall topic](https://crackmlinterview.com/topic/precision-recall): reported questions that implement or reason about these metrics.
- [Evaluation topic](https://crackmlinterview.com/topic/evaluation): broader evaluation questions, including offline vs online.
- [Class imbalance topic](https://crackmlinterview.com/topic/class-imbalance): practice the imbalanced-data variants.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
