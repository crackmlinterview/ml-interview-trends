---
title: How to explain prompting and context windows in an ML interview
description: Prompt structure, few-shot examples, structured output, context window limits and token budgeting, explained for ML interviews.
---

# How to explain prompting and context windows in an ML interview

A prompt is the full input to the model: instructions, examples, data and the user request. The context window is the maximum number of tokens the model can handle in one call, input and output together. Good answers treat both as engineering: structure, testing and budgeting.

## What interviewers ask

- How would you structure a prompt for a production task?
- When do few-shot examples help?
- How do you get reliable structured output such as JSON?
- What is a context window, and what happens when you exceed it?
- How do you fit a long document into a limited window?
- Does a longer context window remove the need for retrieval?
- How do you test and version prompts?

## A strong answer

**Structure.** A solid prompt separates its parts clearly: the role and goal, the rules and constraints, the output format, examples, and then the input data. Keep untrusted input visibly delimited from instructions. Be specific about what to do, and also about what to do when the input is unclear or the answer is missing.

**Examples.** Few-shot examples show format and edge cases better than description. Choose varied, correct examples. Poor or biased examples teach the wrong pattern, and the model may copy their surface form.

**Reasoning.** For multi-step problems, asking the model to work step by step before answering often helps accuracy, at the cost of more tokens and latency. If you need a clean answer, have it reason first and then give a separate final answer field.

**Structured output.** Define the schema, show an example, and validate the result in code. Many APIs offer constrained decoding or schema-enforced output, which makes the format reliable. Even then, validate values, and retry with the error message on failure.

**Tokens and the window.** Models read tokens, not characters or words. A token is often a word fragment, so counts differ from word counts and vary by language and content. The window holds the prompt plus the generated output. Exceeding it means truncation or an error, depending on the system.

**Fitting long input.** Options, from simple to complex:

| Approach | Use when |
|---|---|
| Trim irrelevant sections | You know what matters |
| Summarize older content | Conversation history grows |
| Retrieve only relevant chunks | Corpus is large |
| Map-reduce: process parts, then combine | Document is large and the task decomposes |

**Long context is not free.** Cost and latency rise with input length. Models may use information in the middle of a long input less reliably than at the edges, so test your own task rather than assuming. Retrieval still helps with cost, freshness and permissions.

**Prompt engineering as software.** Store prompts in version control, run them against a fixed evaluation set after every change, and watch for regressions when the underlying model changes.

## Common mistakes

- Mixing untrusted user text into instructions without delimiting it.
- Changing a prompt based on one failing example, with no test set.
- Assuming JSON in the prompt guarantees valid JSON.
- Ignoring the output tokens when budgeting the window.
- Treating a bigger window as a replacement for good context selection.

## Follow-up questions

- How would you budget tokens across system prompt, history, retrieved text and output?
- How do you stop a user from overriding your instructions?
- What changes in a prompt when you switch to a different model?
- How do you reduce cost for a prompt that repeats a long fixed prefix?
- How do you decide between few-shot prompting and fine-tuning?

## Practice with real questions

- [Tokenization problems](https://crackmlinterview.com/topic/tokenization): how text becomes tokens, which drives window budgeting.
- [LLM problems](https://crackmlinterview.com/topic/llm): reported questions on using language models in products.
- [Chatbot problems](https://crackmlinterview.com/topic/chatbot): conversation history and context management.
- [AI and LLM application round](https://crackmlinterview.com/fde/ai-applications): structured outputs and prompts in applied loops.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
