---
title: How to explain linear and logistic regression in an ML interview
description: Assumptions, closed-form and gradient solutions, the log-loss derivation, regularization and interpretation for linear and logistic regression.
---
# How to explain linear and logistic regression in an ML interview

Linear regression fits a weighted sum of features by minimizing squared error. Logistic regression passes that sum through a sigmoid and minimizes log loss. Both are convex, interpretable, and a common starting point for follow-up questions.

## What interviewers ask

- Derive the normal equation for linear regression.
- What assumptions does linear regression make?
- Why not use squared error for classification?
- Derive the gradient of logistic regression loss.
- How do you interpret a coefficient in each model?
- What happens with correlated features, or perfectly separable classes?
- Implement either one with NumPy.

## A strong answer

**Linear regression.** Model `y_hat = X w`. Loss: `L(w) = (1/n) ||y - X w||^2`. Setting the gradient to zero gives the normal equation:

```
w = (X^T X)^(-1) X^T y
```

If `X^T X` is singular (collinear features, or more features than samples), the inverse does not exist or is unstable. Add an L2 penalty (ridge), or use a pseudo-inverse. For large data, use gradient descent: `grad = -2/n * X^T (y - X w)`.

Assumptions behind inference (confidence intervals, p-values): a linear relationship, independent errors, constant error variance, and roughly normal errors. Predictions can be useful even when some are violated. Minimizing squared error is maximum likelihood under Gaussian noise.

**Logistic regression.** Model the probability of the positive class:

```
p = sigmoid(z) = 1 / (1 + exp(-z)),   z = w . x + b
loss = -[ y * log(p) + (1 - y) * log(1 - p) ]
```

The gradient has the same shape as in linear regression:

```
dL/dw = (1/n) * X^T (p - y)
```

There is no closed-form solution, so use gradient descent or a second-order method. The loss is convex, so there is one global minimum.

```python
import numpy as np

def sigmoid(z):
    return 1.0 / (1.0 + np.exp(-z))

def fit_logreg(X, y, lr=0.1, steps=1000, lam=0.0):
    # assumes X already has a column of ones, so the intercept is part of w
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        p = sigmoid(X @ w)
        grad = X.T @ (p - y) / len(y) + lam * w
        w -= lr * grad
    return w
```

For numerical safety, use a stable sigmoid and compute loss from logits rather than from raw probabilities.

**Why not squared error for classification?** With a sigmoid output, squared error is not convex in the weights and gives weak gradients when the model is confidently wrong. Log loss is the negative log-likelihood of a Bernoulli model.

**Interpretation.** In linear regression, a coefficient is the change in the prediction per unit change in the feature, holding others fixed. In logistic regression, it is the change in log-odds. `exp(w_j)` is the odds ratio.

**Pitfalls.**

| Situation | Effect | Fix |
|---|---|---|
| Collinear features | Unstable, hard-to-read coefficients | Ridge, drop features |
| Perfect separation | Weights grow without bound | Regularize |
| Unscaled features | Slow gradient descent, uneven penalty | Standardize |
| Outliers | Squared error is sensitive | Robust loss, clip, inspect |

For more than two classes, use softmax with cross-entropy.

## Common mistakes

- Calling logistic regression a "linear classifier" without noting the decision boundary is linear in the features, but the probability is not.
- Writing the logistic gradient with an extra sigmoid-derivative term. It cancels under log loss.
- Inverting `X^T X` in production instead of using a stable solver.
- Reading coefficients as importance when features have different scales.
- Forgetting the intercept.

## Follow-up questions

- How does L1 vs L2 regularization change the solution?
- How would you add interaction or polynomial terms?
- What is the relationship between logistic regression and a one-neuron network?
- How do you handle imbalanced classes in logistic regression?
- How do you check whether the predicted probabilities are calibrated?

## Practice with real questions

- [Linear regression topic](https://crackmlinterview.com/topic/linear-regression): reported questions that implement or derive it.
- [Gradient descent topic](https://crackmlinterview.com/topic/gradient-descent): practice the optimization loop behind both models.
- [From-scratch topic](https://crackmlinterview.com/topic/from-scratch): NumPy implementations are a frequent format.
- [Practice decks](https://crackmlinterview.com/practice): interactive ML coding problems you can run in the browser.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
