---
title: How to evaluate LLM systems in an ML interview
description: How to build an evaluation set, choose metrics, use LLM-as-judge carefully, and run offline and online evaluation for language model products.
---

# How to evaluate LLM systems in an ML interview

Evaluating an LLM system means measuring task success on realistic inputs, repeatably. Build a labeled test set, pick metrics that match the task, check any automatic judge against human labels, and watch the system after launch. Say this early; many candidates skip straight to model names.

## What interviewers ask

- How would you evaluate a chatbot, summarizer or RAG system?
- How do you build an evaluation set from scratch?
- What are the risks of using a language model as a judge?
- How do you measure hallucination?
- How would you compare two prompts or two models?
- What is the difference between offline and online evaluation?
- How do you evaluate an agent?

## A strong answer

**Start from the task.** Define what a good output is for this product. Write it as a rubric: correct, grounded in sources, right format, safe, appropriately concise.

**Build the test set.** Collect real or realistic inputs, cover common cases and hard edge cases, and label expected outputs or criteria. Keep it separate from any data used to tune prompts or train. Add every production failure you find. Size it so differences you care about are visible, and report uncertainty.

**Choose metrics by task type.**

| Task | Useful measures |
|---|---|
| Classification or extraction | Accuracy, precision, recall, F1 against labels |
| Exact answers | Exact match, or a checker on the final value |
| Code | Whether tests pass |
| Retrieval | Recall at k, mean reciprocal rank |
| Open-ended text | Rubric scores from humans or a judge model |
| Summarization | Faithfulness to the source plus coverage |

Overlap metrics against reference text, such as n-gram scores, are cheap but correlate weakly with quality for open-ended generation. Use them with care.

**LLM as judge.** A strong model can score outputs against a rubric at scale. Known biases include preferring longer answers, preferring its own style, and sensitivity to the order of two candidates. Reduce them with clear rubrics, swapping positions in pairwise comparisons, and asking for reasoning before the score. Always check the judge against a sample of human labels before trusting it.

**Hallucination.** Define it relative to a source: a claim not supported by the provided context. Check claims individually against the sources. For closed-book questions, compare against known answers.

**Offline versus online.** Offline evaluation runs a fixed set before release. It is fast and repeatable but may not match real traffic. Online evaluation uses real users: A/B tests, thumbs feedback, task completion, escalation rate. Use offline to gate releases and online to confirm.

**Nondeterminism.** Outputs vary between runs. Fix the sampling settings where possible, run multiple samples, and report averages.

**Agents.** Score the outcome and the path: correct tools, sensible order, number of steps, cost.

## Common mistakes

- Evaluating on a handful of hand-picked examples.
- Tuning the prompt on the same set you report results on.
- Trusting a judge model without comparing it to humans.
- Reporting one metric that hides failures in a segment. Slice by input type.
- Ignoring cost and latency in the comparison.

## Follow-up questions

- How would you detect a regression when you change a prompt?
- How many examples do you need to tell two systems apart?
- How do you evaluate when there is no single correct answer?
- How would you monitor quality after launch?
- How do you handle test set contamination?

## Practice with real questions

- [Evaluation problems](https://crackmlinterview.com/topic/evaluation): reported questions on metrics and test design.
- [Evaluation metrics guide](https://crackmlinterview.com/guides/evaluation-metrics-classification-interview-questions): the classification metrics that underlie many LLM evaluations.
- [Precision and recall problems](https://crackmlinterview.com/topic/precision-recall): practice computing and interpreting them.
- [LLM system design answers](https://crackmlinterview.com/guides/how-to-answer-llm-system-design-interview-questions): shows where evaluation fits in a full design.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
