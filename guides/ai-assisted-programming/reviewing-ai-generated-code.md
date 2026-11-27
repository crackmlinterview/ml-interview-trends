---
title: Reviewing AI-generated code in an interview
description: A checklist for reviewing code from an AI assistant in a coding interview: correctness, edge cases, security, complexity and style.
---

# How do you review AI-generated code in an interview?

Read it as you would read a colleague's pull request. Check correctness first, then edge cases, security, complexity and style. Say what you check out loud.

## What interviewers ask

- "Review this code. What would you flag?"
- "Why do you trust this output?"
- "What edge cases does it miss?"
- "Is this safe to run on user input?"
- "What is its time and space complexity?"
- "What would you change before merging?"

## A strong answer

Generated code often looks confident and clean. That tells you nothing about whether it is right. Work through the same list each time.

| Area | What to check |
|---|---|
| Correctness | Does it solve the stated problem? Trace one example by hand. |
| Edge cases | Empty input, one item, duplicates, negative or zero values, very large input. |
| Security | Untrusted input, injection, hard-coded secrets, unsafe file or shell use. |
| Complexity | Time and space. Look for hidden loops or repeated work. |
| Style | Clear names, small functions, matches the surrounding code. |

**Correctness.** Compare the code to the requirement, line by line. Check boundaries and off-by-one errors. Confirm it calls only functions and options that really exist. Assistants can invent them.

**Edge cases.** Name the inputs most likely to break it. Then run them.

**Security.** Ask where data comes from. Anything from a user or a network needs validation. Never put secrets in code.

**Complexity.** State the cost in Big-O terms. If a better approach exists, say so and why.

**Style.** Remove dead code and needless abstraction. Match naming and formatting already in use.

**Finish with a test.** A short run that passes is stronger evidence than reading alone.

## Common mistakes

- Judging by how tidy the code looks.
- Reviewing only the happy path.
- Not checking that called functions exist.
- Ignoring complexity because the example is small.
- Rewriting everything instead of making targeted fixes.

## Follow-up questions

- "Which of these checks do you do first, and why?"
- "How would you review a very large generated change?"
- "What would make you reject the output completely?"

## Practice with real questions

- [Questions tagged code-review](https://crackmlinterview.com/topic/code-review) train you to spot problems in code you did not write.
- [Edge cases](https://crackmlinterview.com/topic/edge-cases) is a good place to build the habit of checking boundaries.
- [Real problems](https://crackmlinterview.com/problems) give you your own solution to compare with generated code.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
