---
title: How to explain fine-tuning and alignment in an ML interview
description: Supervised fine-tuning, parameter-efficient methods like LoRA, and preference tuning explained in general terms, with when to choose each.
---

# How to explain fine-tuning and alignment in an ML interview

Fine-tuning continues training a pretrained model on a smaller, targeted dataset. Supervised fine-tuning teaches format and behavior from examples. Parameter-efficient methods such as LoRA do this by training few parameters. Preference tuning then steers the model toward outputs people rate as better.

## What interviewers ask

- When would you fine-tune instead of prompting or using retrieval?
- What is supervised fine-tuning, and what does the data look like?
- How does LoRA work, and why does it save memory?
- What is the idea behind preference tuning?
- What is catastrophic forgetting, and how do you limit it?
- How would you build a fine-tuning dataset?
- How do you know fine-tuning helped?

## A strong answer

**Start with the decision.** Try prompting first, then retrieval for missing knowledge. Fine-tune when you need a consistent style or format, a narrow skill, lower latency from shorter prompts, or behavior that prompts cannot hold reliably. Fine-tuning is a poor way to add facts that change often.

**Supervised fine-tuning (SFT).** Train on pairs of prompt and desired response with the usual next-token loss. In chat-style data the loss is commonly computed only on the response tokens. Data quality dominates: a small set of clean, diverse, consistent examples often beats a large noisy one. Hold out a validation set.

**Parameter-efficient fine-tuning.** Full fine-tuning updates every weight, and the optimizer state costs extra memory. Parameter-efficient methods freeze the base model and train a small addition.

LoRA, in plain terms: for a weight matrix `W`, learn a low-rank update, so the layer computes `W x + B A x`, where `A` and `B` are thin matrices with a small rank `r`. Only `A` and `B` are trained. This cuts trainable parameters and optimizer memory a lot. After training you can merge the update into `W`, so inference cost does not grow. You can also keep several small adapters for one base model. Quantizing the frozen base weights to save more memory is a common extension.

**Preference tuning.** After SFT, you may want the model to prefer better answers over worse ones. Data is a prompt with a preferred and a rejected response. One family trains a reward model on these comparisons, then optimizes the language model against it with reinforcement learning, with a penalty that keeps it close to a reference model. Another family optimizes directly on the preference pairs with a classification-style loss, without a separate reward model or an online sampling loop. Say that both aim at the same goal and that the direct approach is simpler to run.

| Method | Changes | Needs |
|---|---|---|
| Prompting | Nothing in the model | Good instructions and examples |
| SFT | Behavior and format | Demonstrations |
| LoRA-style tuning | Same, cheaper | Demonstrations, less memory |
| Preference tuning | Which outputs are favored | Ranked or paired outputs |

**Evaluation.** Compare against the base model with prompting on a held-out set that matches production. Also check for regressions on general tasks, since narrow tuning can hurt them.

## Common mistakes

- Fine-tuning to inject frequently changing knowledge instead of using retrieval.
- Evaluating on data that overlaps the training set.
- Claiming LoRA adds no quality cost. It is a trade-off that depends on rank and task.
- Treating preference tuning as a source of new knowledge. It shapes choices among outputs the model can already produce.
- Skipping a baseline with a well-written prompt.

## Follow-up questions

- How do you choose the LoRA rank and which layers to adapt?
- What can go wrong if preference data is labeled inconsistently?
- How would you detect that a tuned model has forgotten earlier skills?
- Why keep a reference model during preference optimization?
- How much data do you need, and how would you find out?

## Practice with real questions

- [Top AI engineer questions](https://crackmlinterview.com/guides/top-ai-engineer-interview-questions-openai-anthropic-databricks): common AI engineer interview questions to practise after this page.
- [LLM problems](https://crackmlinterview.com/topic/llm): reported questions on training and adapting language models.
- [Gradient descent problems](https://crackmlinterview.com/topic/gradient-descent): the optimization basics that fine-tuning builds on.
- [Browse all problems](https://crackmlinterview.com/problems): filter by topic and company.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
