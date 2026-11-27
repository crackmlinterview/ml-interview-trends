---
title: How to explain clustering and PCA in an ML interview
description: How k-means, hierarchical and density-based clustering work, how to choose k, and how PCA finds directions of maximum variance.
---
# How to explain clustering and PCA in an ML interview

Clustering groups similar points without labels. PCA finds the orthogonal directions that capture the most variance, so you can compress data or remove correlated features. Both depend heavily on feature scaling and on your distance notion.

## What interviewers ask

- Explain k-means. What does it optimize, and does it converge?
- How do you choose the number of clusters?
- When does k-means fail?
- How do DBSCAN or hierarchical clustering differ?
- Explain PCA. How do eigenvectors and SVD relate to it?
- How many components do you keep?
- Implement k-means or PCA in NumPy.

## A strong answer

**K-means.** It minimizes within-cluster squared distance to centroids:

```
J = sum_i || x_i - mu_{c(i)} ||^2
```

Alternate two steps: assign each point to the nearest centroid, then move each centroid to the mean of its points. Each step cannot increase `J`, so it converges, but only to a local minimum. Run several random starts, or use k-means++ initialization.

```python
import numpy as np

def kmeans(X, k, iters=100, seed=0):
    rng = np.random.default_rng(seed)
    mu = X[rng.choice(len(X), k, replace=False)]
    for _ in range(iters):
        d = ((X[:, None, :] - mu[None, :, :]) ** 2).sum(-1)
        labels = d.argmin(1)
        new = np.array([X[labels == j].mean(0) if (labels == j).any() else mu[j]
                        for j in range(k)])
        if np.allclose(new, mu):
            break
        mu = new
    return labels, mu
```

K-means assumes roughly round, similar-sized clusters and is sensitive to scale and outliers. Choosing k: plot `J` against k and look for an elbow, use the silhouette score, or choose by the downstream use. The elbow is often ambiguous, so say so.

| Method | Idea | Good for | Weak spot |
|---|---|---|---|
| K-means | Centroids, squared distance | Large data, round clusters | Needs k, non-convex shapes |
| Hierarchical | Merge or split, gives a dendrogram | Small data, nested structure | Cost grows quickly with n |
| DBSCAN | Dense regions separated by sparse ones | Arbitrary shapes, finds noise | Varying density, parameter choice |
| Gaussian mixture | Soft assignments via EM | Overlapping clusters | Needs k, local optima |

**PCA.** Center the data, then find the unit vector `v` that maximizes the variance of the projection `X v`. The solutions are the eigenvectors of the covariance matrix `C = X^T X / (n - 1)`, ordered by eigenvalue. The eigenvalue is the variance along that component.

```python
def pca(X, m):
    Xc = X - X.mean(0)
    U, S, Vt = np.linalg.svd(Xc, full_matrices=False)
    components = Vt[:m]
    explained = (S ** 2) / (S ** 2).sum()
    return Xc @ components.T, components, explained[:m]
```

The SVD of the centered data gives the same directions without forming the covariance matrix, and is more stable. Pick the number of components by the cumulative explained variance, or by what a downstream model needs. Standardize features first if their units differ.

## Common mistakes

- Running k-means or PCA without scaling features.
- Forgetting to center the data before PCA.
- Presenting the elbow or silhouette as a proof of the right k.
- Treating principal components as always meaningful. High variance is not the same as high signal.
- Using PCA for categorical data without thought.
- Saying k-means finds the global optimum.

## Follow-up questions

- Why is k-means guaranteed to terminate?
- How would you cluster text or embeddings, and which distance would you use?
- How is PCA related to a linear autoencoder?
- When would you use t-SNE or UMAP, and what can you not conclude from their plots?
- How do you evaluate clusters when there are no labels?

## Practice with real questions

- [Clustering topic](https://crackmlinterview.com/topic/clustering): reported clustering questions.
- [K-means topic](https://crackmlinterview.com/topic/k-means): implementation-style questions.
- [Linear algebra topic](https://crackmlinterview.com/topic/linear-algebra): the math behind PCA.
- [Practice decks](https://crackmlinterview.com/practice): runnable NumPy-style ML coding problems.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
