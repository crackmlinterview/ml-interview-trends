---
title: How to explain decision trees, random forests and gradient boosting in an interview
description: How trees split, why bagging and boosting work, and when to choose a random forest or gradient boosted trees.
---
# How to explain decision trees, random forests and gradient boosting in an interview

A tree splits data greedily to make groups purer. A random forest averages many decorrelated trees to cut variance. Gradient boosting adds small trees one at a time, each fitting the errors of the ensemble so far, to cut bias.

## What interviewers ask

- How does a decision tree choose a split?
- Why do single trees overfit, and how do you control that?
- How does a random forest reduce variance?
- What is the difference between bagging and boosting?
- How does gradient boosting work, step by step?
- When would you pick boosted trees over a neural network?
- How do you compute feature importance, and what are its pitfalls?

## A strong answer

**Single tree.** At each node, try candidate splits (feature, threshold) and pick the one that most reduces impurity. For classification, two common impurities are:

```
Gini    = 1 - sum_k p_k^2
Entropy = - sum_k p_k * log(p_k)
```

For regression, the usual criterion is the reduction in squared error (variance) in the children. Trees need no feature scaling and handle mixed feature types, but a deep tree memorizes noise. Control depth, minimum samples per leaf, or prune.

**Random forest.**

1. Draw a bootstrap sample for each tree.
2. At each split, consider only a random subset of features.
3. Grow deep trees and average (regression) or vote (classification).

Averaging many high-variance, low-bias trees lowers variance. The feature subsampling makes the trees less correlated, which is what makes averaging work well. Out-of-bag samples give a free validation estimate.

**Gradient boosting.** Build the model in stages. With squared error, the idea is simple:

```python
pred = np.full(len(y), y.mean())
for _ in range(n_trees):
    residual = y - pred            # negative gradient of squared error
    tree = fit_small_tree(X, residual)
    pred += learning_rate * tree.predict(X)
```

For other losses, each tree fits the negative gradient of the loss with respect to the current prediction. Key knobs: learning rate (smaller needs more trees), tree depth (shallow trees), number of trees (use early stopping), and subsampling.

| | Random forest | Gradient boosting |
|---|---|---|
| Trees built | Independently | Sequentially |
| Main effect | Lower variance | Lower bias |
| Tree depth | Deep | Shallow |
| Overfitting risk | Lower | Higher; needs tuning |
| Parallel training | Easy | Per-tree only |

**Practical points.** Gradient boosted trees are a strong default on tabular data. Impurity-based feature importance is biased toward high-cardinality features. Permutation importance on held-out data is more reliable. Trees cannot extrapolate beyond the range seen in training.

## Common mistakes

- Saying a forest reduces bias. It mainly reduces variance.
- Forgetting that feature subsampling is what decorrelates the trees.
- Describing boosting as "just weighting samples". That is one variant. Gradient boosting fits gradients.
- Trusting default impurity importance without caveats.
- Scaling features for trees. It is unnecessary.
- Tuning boosting without early stopping on a validation set.

## Follow-up questions

- Why does a smaller learning rate usually need more trees?
- How do trees handle missing values and categorical features?
- Why can't a tree model extrapolate a linear trend?
- How would you explain a forest's prediction to a stakeholder?
- What changes if you boost with log loss instead of squared error?

## Practice with real questions

- [Machine learning topic](https://crackmlinterview.com/topic/machine-learning): reported questions on core algorithms.
- [Feature engineering guide](https://crackmlinterview.com/guides/feature-engineering-interview-questions): tabular models live and die by features.
- [Classic ML practice](https://crackmlinterview.com/classic): practice explaining ensemble methods out loud.
- [ML coding topic](https://crackmlinterview.com/topic/ml-coding): implement splits and simple learners from scratch.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
