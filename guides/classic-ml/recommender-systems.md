---
title: How to explain recommender systems in an ML interview
description: Collaborative filtering, matrix factorization, two-tower retrieval, ranking, cold start and evaluation for recommendation interview questions.
---
# How to explain recommender systems in an ML interview

Most large recommenders work in stages: retrieve hundreds to thousands of candidates cheaply, rank them with a richer model, then re-rank for business rules and diversity. Know the main model families, cold start, and how to evaluate offline and online.

## What interviewers ask

- Design a recommender for a feed, shop or video product.
- Explain collaborative filtering and matrix factorization.
- What is a two-tower model, and why use it for retrieval?
- How do you handle cold start for new users and items?
- Which offline metrics do you use, and why might they disagree with an A/B test?
- How do you deal with popularity bias and feedback loops?
- How do you train on implicit feedback such as clicks?

## A strong answer

**Collaborative filtering** uses interaction data only. Neighborhood methods find similar users or items. **Matrix factorization** learns a vector for each user and item so that the dot product predicts the interaction:

```
r_hat(u, i) = p_u . q_i  (+ biases)
min  sum over observed (u,i) of (r_ui - p_u . q_i)^2 + lambda (||p_u||^2 + ||q_i||^2)
```

Solve with SGD or alternating least squares. For implicit data (clicks, views), missing entries are not "dislikes", so treat observed events as positives, sample negatives, and use a ranking-oriented or logistic loss.

**Content-based** methods use item and user features. They help with new items, but can be narrow.

**Two-tower retrieval.** One network embeds the user and context, another embeds the item. Score is the dot product. Item embeddings can be precomputed and indexed for approximate nearest neighbor search, so retrieval over a huge catalog is fast. The limit: user and item only interact through one dot product, so it is less expressive than a ranker.

**Pipeline.**

| Stage | Goal | Typical choices |
|---|---|---|
| Retrieval | High recall, very cheap | Two-tower plus ANN search, popularity, co-visitation |
| Ranking | Precision on a few hundred items | Gradient boosted trees or a deep model with cross features |
| Re-ranking | Policies and diversity | Filters, de-duplication, freshness, fairness rules |

**Cold start.** New users: use popularity, context, onboarding questions, or session behavior. New items: use content features and a small exploration budget (for example, a bandit approach).

**Evaluation.** Offline: recall@k, precision@k, MAP, NDCG, plus coverage and diversity. Use a time-based split, not a random one, so you do not train on the future. Online: A/B tests on engagement, retention and guardrails. Offline ranking metrics are biased by what the old system showed, so a gain offline may not transfer.

**Known problems.** Popularity bias, position bias in click logs (items shown higher get more clicks), and feedback loops where the model trains on its own recommendations. Mitigate with exploration, position features or debiasing, and logging propensities.

A tiny scoring sketch:

```python
import numpy as np
scores = item_emb @ user_emb          # (num_items,)
top_k = np.argsort(-scores)[:k]
```

## Common mistakes

- Treating missing interactions as negative labels.
- Randomly splitting interaction logs and leaking future behavior.
- Skipping the multi-stage design and scoring the whole catalog with a heavy model.
- Optimizing clicks only, ignoring long-term value and guardrails.
- Ignoring position bias in training data.
- Forgetting latency and freshness requirements.

## Follow-up questions

- How would you choose negatives for a two-tower model?
- How do you refresh embeddings and the ANN index for new items?
- What objective would you use when you care about several outcomes (click, purchase, hide)?
- How do you measure diversity, and what do you trade for it?
- How do you detect that the system is amplifying a narrow set of items?

## Practice with real questions

- [Recommendation topic](https://crackmlinterview.com/topic/recommendation): reported recommender questions.
- [Two-tower topic](https://crackmlinterview.com/topic/two-tower): retrieval model questions.
- [Cold start topic](https://crackmlinterview.com/topic/cold-start): practice the new-user and new-item cases.
- [ML system design preparation guide](https://crackmlinterview.com/guides/how-to-prepare-ml-system-design-interview): put the recommender into a full design answer.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
