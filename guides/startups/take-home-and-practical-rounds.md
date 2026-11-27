---
title: How to approach a take-home or practical round in an ML interview
description: How to handle take-home assignments and practical rounds in ML and AI interviews, from scoping to write-up, without overbuilding.
---

# How to approach a take-home or practical round in an ML interview

A take-home or practical round tests whether you can finish real work, not only solve puzzles. Read the brief carefully, scope it, build a simple working version first, and explain your choices clearly. Formats vary, so confirm the rules before you start.

## What interviewers ask

- "Build a small service or script that does X. You have a few days."
- "Here is a dataset. Train a model, evaluate it, and tell us what you would do next."
- "Here is a buggy codebase. Find and fix the problem."
- "Build a small feature on top of a language model and show how you know it works."
- "Pair with us for an hour on a practical task."
- "Walk us through your submission and the trade-offs you made."

## A strong answer

**Before you start**

- Confirm the time expectation, allowed tools, and what the reviewers will read.
- If the time limit is soft, stay inside it anyway. Overbuilding rarely helps.
- Write down your assumptions. Ask questions if the brief allows it.

**While you build**

1. Get an end-to-end version running early, even a crude one.
2. Pick a simple baseline before anything complex. For ML tasks, compare against it.
3. Split data sensibly and avoid leakage. Say how you did it.
4. Add a few tests for the parts most likely to break.
5. Keep the code readable. Reviewers read a lot of submissions.

**What to hand in**

| Part | What it should say |
|---|---|
| README | How to run it, in a few commands |
| Approach | What you built and why, in plain words |
| Results | What you measured and how |
| Limits | What does not work yet, honestly |
| Next steps | What you would do with more time |

The write-up often matters as much as the code. A short, honest note about limits tends to read better than a claim that everything works.

**In a live practical round**, talk while you work. Say what you are trying, run the code often, and ask when something is unclear.

If AI coding tools are allowed, use them the way you would at work, and be ready to explain every line you submit.

## Common mistakes

- Spending far more time than asked, then submitting something hard to read.
- Starting with a complex model and no baseline.
- Skipping evaluation, or evaluating on data the model saw.
- A submission that does not run on a clean machine.
- Hiding limitations instead of naming them.
- Submitting code you cannot explain.

## Follow-up questions

- "Why did you choose this approach over the alternatives?"
- "How would you change this to handle ten times the data?"
- "What would you monitor if this ran in production?"
- "What is the weakest part of your submission?"
- "How would you test this?"

## Practice with real questions

- [How to pass an ML take-home assignment](https://crackmlinterview.com/guides/how-to-pass-ml-take-home-assignment): a fuller walkthrough of the take-home format.
- [Take-home questions by topic](https://crackmlinterview.com/topic/take-home): reported take-home style problems to try under a time limit.
- [Practice decks](https://crackmlinterview.com/practice): hands-on ML coding you can run and test in the browser.
- [Problems](https://crackmlinterview.com/problems): filter by type and pick practical tasks to rehearse.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
