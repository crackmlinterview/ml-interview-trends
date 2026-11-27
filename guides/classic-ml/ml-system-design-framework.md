---
title: A repeatable framework for ML system design interviews
description: A step-by-step structure for ML system design answers: clarify, data, features, model, evaluation, serving and monitoring.
---
# A repeatable framework for ML system design interviews

Use the same seven steps every time: clarify, data, features, model, evaluation, serving, monitoring. A fixed order keeps you from jumping to a model before the problem is defined, and it shows the interviewer how you think.

## What interviewers ask

- Design a recommendation or ranking system for a product.
- Design a fraud, spam or abuse detection system.
- Design a search or ads relevance system.
- How would you build and monitor this model in production?
- How would you launch it safely and know it works?
- Walk me through the tradeoffs in your design.

## A strong answer

Spend a minute outlining the steps, then go through them. State assumptions out loud.

**1. Clarify.** Ask about the product goal, users, scale, latency limit, and what a wrong prediction costs. Turn it into an ML task: classification, ranking, regression, generation. Name one business metric and one or two guardrails.

**2. Data.** What labels exist? Explicit labels, implicit signals (clicks), human labeling, or none? Note label delay, noise and bias. Say how you split: by time or by user group, to avoid leakage. Cover volume, freshness, privacy and logging.

**3. Features.** Group them: user, item or context, and interaction features. Mention how each is computed. Keep the same logic for training and serving to avoid training-serving skew, for example with a shared feature definition or a feature store. Mention embeddings and handling of missing or rare values.

**4. Model.** Start with a simple baseline (heuristic or linear model), then justify a stronger one. Say why: data size, latency, interpretability. For big candidate sets, use stages: cheap retrieval, then a heavier ranker. Name the loss and how it matches the metric.

**5. Evaluation.** Offline metrics that fit the task (precision/recall, NDCG, calibration, and so on), sliced by important segments. Then online: an A/B test with the success metric and guardrails. Explain why offline and online can differ.

**6. Serving.** Batch or real time? Estimate request rate and latency budget. Cover caching, precomputed embeddings, fallbacks when the model fails, and rollout: shadow mode, canary, gradual ramp, and a way to roll back.

**7. Monitoring and iteration.** Watch input data (feature drift, missing values), predictions (score distribution), and outcomes (the business metric, label-based metrics once labels arrive). Set alerts and a retraining plan. Mention feedback loops, where the model changes the data it later trains on.

| Step | One-line check |
|---|---|
| Clarify | Do I know the goal, constraint and metric? |
| Data | Do I know the labels and how they could mislead? |
| Features | Same at training and serving? |
| Model | Baseline first, stronger model justified? |
| Evaluation | Offline metric tied to the online one? |
| Serving | Latency, scale, fallback, rollout? |
| Monitoring | How do I notice it getting worse? |

**Pacing.** Roughly: a few minutes to clarify, most of the time on data, model and evaluation, and a closing pass on serving and monitoring. Adapt to what the interviewer wants to dig into.

## Common mistakes

- Naming a model in the first minute.
- Never asking about scale, latency or the cost of errors.
- Random train/test splits on time-dependent data.
- Describing offline evaluation only, with no launch or A/B plan.
- Ignoring monitoring, drift and label delay.
- Listing every possible technique instead of making and defending choices.

## Follow-up questions

- What would you do if you had ten times less labeled data?
- How would you detect training-serving skew?
- How do you decide when to retrain?
- What would you change if latency had to drop by half?
- How would you roll this out to avoid harming users?

## Practice with real questions

- [ML system design topic](https://crackmlinterview.com/topic/ml-system-design): reported design questions from interviews.
- [How to prepare for ML system design](https://crackmlinterview.com/guides/how-to-prepare-ml-system-design-interview): a longer preparation plan.
- [Monitoring topic](https://crackmlinterview.com/topic/monitoring): practice the production-health part of the answer.
- [Problems](https://crackmlinterview.com/problems): browse the full set of reported questions.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
