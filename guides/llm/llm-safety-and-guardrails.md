---
title: How to explain LLM safety and guardrails in an ML interview
description: Prompt injection, jailbreaks, data leakage, input and output filters, and layered defenses for LLM applications, explained for ML interviews.
---

# How to explain LLM safety and guardrails in an ML interview

No single control makes a language model application safe. A strong answer lists the threats, then describes layers: limit what the system can do, check inputs and outputs, test adversarially, and monitor in production. Lead with limiting capability, since filters can be bypassed.

## What interviewers ask

- What is prompt injection, and how do you defend against it?
- What is the difference between a jailbreak and prompt injection?
- How would you stop a model from leaking private data?
- How would you design input and output guardrails?
- How do you handle harmful or policy-violating content?
- How would you red-team an LLM application?
- How do you balance safety with usefulness?

## A strong answer

**Threats.** Name them first.

| Threat | What happens |
|---|---|
| Direct prompt injection | A user writes instructions that override yours |
| Indirect prompt injection | Retrieved pages, emails or tool output contain hidden instructions |
| Jailbreak | A user tries to get the model to ignore its safety training |
| Data leakage | The model reveals system prompts, other users' data or secrets in context |
| Unsafe actions | An agent with tools does something harmful or irreversible |
| Harmful content | Output that is toxic, dangerous or violates policy |
| Hallucination | Confident false statements, risky in medical, legal or financial settings |

**Core principle.** The model cannot reliably tell instructions from data in the same context. Do not rely on the prompt alone to enforce a rule. Enforce important rules in code outside the model.

**Layered defenses.**

1. Least privilege. Give tools and credentials only the access the task needs. Scope data access to the current user, applied in the retrieval and tool layer, not in the prompt.
2. Human approval for high-impact or irreversible actions.
3. Input checks. Classifiers or rules for abuse, plus length limits and delimiting untrusted text.
4. Output checks. Validate format, run content classifiers, detect sensitive data patterns, and verify citations for grounded answers.
5. Isolation. Run generated code in a sandbox. Do not put secrets in the prompt.
6. Logging and monitoring, with a path to disable features quickly.

**Alignment training versus guardrails.** Safety training of the model itself reduces harmful behavior but is not a guarantee. Guardrails around the model add independent checks. Use both.

**Red-teaming.** Build a set of adversarial prompts across your threat list, run it on every release, and add real incidents to it. Track attack success rate and the false refusal rate.

**Trade-offs.** Stricter filters block more attacks and also refuse more legitimate requests. Measure both errors, in the style of precision and recall, and tune to the product's risk. A medical tool and a creative-writing tool should choose differently.

**Privacy.** Minimize the personal data you send to the model, redact where possible, set retention rules, and be clear on what is logged.

## Common mistakes

- Saying "we told the model not to" as a complete defense.
- Giving an agent broad permissions and relying on a filter to catch bad calls.
- Checking only user input, and trusting retrieved documents and tool results.
- Measuring only how many attacks are blocked, not how many valid requests are refused.
- Treating safety as a one-time launch checklist rather than ongoing testing.

## Follow-up questions

- How would you protect an email-summarizing assistant from instructions hidden in an email?
- How would you let a model use a user's data without leaking it to other users?
- How do you evaluate a content classifier used as a guardrail?
- When is it right to refuse, and when to answer with a caution?
- What would you log, and what would you avoid logging?

## Practice with real questions

- [Guardrails problems](https://crackmlinterview.com/topic/guardrails): reported questions on filtering and policy checks.
- [AI safety problems](https://crackmlinterview.com/topic/ai-safety): questions about risks and mitigations.
- [Moderation problems](https://crackmlinterview.com/topic/moderation): classifiers and review pipelines for harmful content.
- [AI and LLM application round](https://crackmlinterview.com/fde/ai-applications): where guardrails come up when building on a model API.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
