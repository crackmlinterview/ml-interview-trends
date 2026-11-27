---
title: Prompting an AI assistant for code in an interview
description: How to write small, well-scoped prompts with context, constraints and tests so an assistant gives code you can trust in a coding interview.
---

# How do you prompt an AI assistant for code in an interview?

Ask for one small piece at a time. Give the context, state the constraints, and say how you will check the result. Small prompts are easier to review and to fix.

## What interviewers ask

- "Show me how you would ask the assistant to start this."
- "Why did you split the task that way?"
- "What context did you give, and what did you leave out?"
- "How did you tell the assistant about edge cases?"
- "The output is wrong. What do you change in your prompt?"

## A strong answer

**1. Plan before you prompt.** Write the steps in your own words. Then turn one step into one request.

**2. Keep steps small.** One function, one fix, one test. Large requests return large code that is hard to review.

**3. Give context.** The assistant only knows what you show it.

- The goal of the function and who calls it.
- Input and output types, with one example each.
- The language and any style rules.
- Names of helper functions it should reuse.

**4. State constraints.** Say what must hold.

- Time and memory limits, if they matter.
- Libraries you may or may not use.
- Behaviour on empty input, duplicates, or invalid values.
- What it must not change.

**5. Ask for tests, or write them.** Give two or three examples with expected results. Better, write the tests yourself and ask for code that passes them.

**A sample prompt**

```text
Write a Python function merge_intervals(intervals) that takes a list
of [start, end] pairs and returns merged, sorted pairs.
Constraints: O(n log n), do not mutate the input, no third-party libraries.
Examples: [[1,3],[2,6]] -> [[1,6]]; [] -> []; [[1,4],[4,5]] -> [[1,5]].
Reply with the function only.
```

**6. Iterate on the prompt.** If the output is wrong, say what is wrong and what you expected. Do not just ask again.

## Common mistakes

- Pasting the whole problem and asking for a full solution.
- Leaving out constraints, then being surprised by a slow or unsafe answer.
- Not giving examples, so the assistant guesses the format.
- Changing many things in one request, so you cannot tell what broke.
- Accepting the output without reading it.

## Follow-up questions

- "How would you prompt differently for a bug fix than for new code?"
- "What do you do when the assistant keeps repeating the same mistake?"
- "Which parts of this task would you not delegate?"

## Practice with real questions

- [How to prepare for an AI coding interview](https://crackmlinterview.com/guides/how-to-prepare-ai-coding-interview) explains how to practise this workflow.
- [Real problems](https://crackmlinterview.com/problems) let you write a precise problem statement in your own words before you ask for code.
- [The ai-coding topic](https://crackmlinterview.com/topic/ai-coding) collects reported questions on this theme.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
