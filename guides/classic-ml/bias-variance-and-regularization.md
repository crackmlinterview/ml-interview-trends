---
title: How to explain bias, variance and regularization in an ML interview
description: A clear way to explain the bias-variance tradeoff, diagnose over and underfitting, and choose between L1, L2, early stopping and other regularizers.
---
# How to explain bias, variance and regularization in an ML interview

Bias is error from a model that is too simple. Variance is error from a model that is too sensitive to the training sample. Regularization trades a little extra bias for a larger drop in variance.

## What interviewers ask

- What is the bias-variance tradeoff?
- How do you tell overfitting from underfitting using learning curves?
- Why does L1 produce sparse weights and L2 does not?
- What does the regularization strength do to bias and variance?
- Your training loss is low and validation loss is high. What do you try?
- Why can very large neural networks still generalize?

## A strong answer

For squared error, expected test error at a point splits into three parts:

```
E[(y - f_hat(x))^2] = Bias^2 + Variance + Irreducible noise
```

- **Bias**: how far the average model (over many training sets) is from the true function.
- **Variance**: how much the fitted model changes between training sets.
- **Noise**: randomness in the labels that no model can remove.

The decomposition is exact for squared error. For other losses, use it as intuition only.

**Diagnosing with curves**

| Symptom | Likely cause | Things to try |
|---|---|---|
| Train error high, validation error high, small gap | High bias (underfit) | Richer model, better features, less regularization, train longer |
| Train error low, validation error much higher | High variance (overfit) | More data, simpler model, more regularization, early stopping, bagging |

**Regularization options**

- **L2 (ridge, weight decay)**: adds `lambda * ||w||_2^2` to the loss. It shrinks weights smoothly and rarely sets them exactly to zero.
- **L1 (lasso)**: adds `lambda * ||w||_1`. The penalty has a corner at zero, so many weights land exactly at zero. This gives feature selection.
- **Elastic net**: a mix of both. It helps when features are correlated.
- **Early stopping**: stop when validation loss stops improving.
- **Dropout, data augmentation, bagging**: reduce variance in other ways.

L2 as a prior: ridge regression is the MAP estimate under a Gaussian prior on weights. Lasso corresponds to a Laplace prior.

A small ridge example in closed form:

```python
import numpy as np

def ridge(X, y, lam):
    d = X.shape[1]
    return np.linalg.solve(X.T @ X + lam * np.eye(d), X.T @ y)
```

Standardize features before L1 or L2. Otherwise the penalty depends on feature units. Usually the intercept is not penalized.

Choose `lambda` by cross-validation, never on the test set.

**Very large networks.** They can fit the training data and still generalize. Part of the reason is implicit regularization from the training procedure, such as SGD and early stopping. The classic U-shaped test-error curve does not always hold: test error can fall again after the model passes the point where it fits the training set (double descent).

## Common mistakes

- Saying "more complex models always overfit". The tradeoff depends on data size and noise.
- Tuning regularization on the test set.
- Forgetting to scale features before penalizing weights.
- Applying the squared-error decomposition to classification accuracy without caveats.
- Treating variance as "noise in the data". It is sensitivity of the fitted model.

## Follow-up questions

- How does bagging reduce variance but not bias?
- Why does adding training data help with variance but not with bias?
- How would you pick lambda, and what is nested cross-validation for?
- Why does L1 behave badly with highly correlated features?
- What is the effect of a smaller learning rate or fewer epochs on the fit?

## Practice with real questions

- [Bias-variance tradeoff guide](https://crackmlinterview.com/guides/how-to-explain-bias-variance-tradeoff-interview): a longer walkthrough of this exact question.
- [Overfitting and regularization guide](https://crackmlinterview.com/guides/how-to-explain-overfitting-and-regularization-interview): covers the follow-ups on remedies.
- [Machine learning topic](https://crackmlinterview.com/topic/machine-learning): browse reported questions that test these fundamentals.
- [Classic ML practice](https://crackmlinterview.com/classic): drill core concepts in a question format.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
