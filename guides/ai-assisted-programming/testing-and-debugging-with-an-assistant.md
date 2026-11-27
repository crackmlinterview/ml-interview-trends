---
title: Testing and debugging with an AI assistant
description: How to use an AI assistant to write tests, reproduce bugs and find root causes in a coding interview, while keeping your own judgement.
---

# How do you test and debug with an AI assistant in an interview?

Use the assistant to speed up tests and to suggest causes. You still reproduce the bug, confirm the cause and decide on the fix. Evidence beats guessing.

## What interviewers ask

- "This test fails. How do you find out why?"
- "How would you write tests for this function?"
- "The assistant suggested a fix. How do you know it is the right one?"
- "How do you reproduce a bug you have only been told about?"
- "What do you do when the fix creates a new failure?"

## A strong answer

**Testing**

- Write the cases that describe the behaviour before asking for code. Include normal, edge and error cases.
- Ask the assistant to propose more cases, then read each one. A generated test can assert the wrong thing.
- Check that a new test fails when the code is wrong. A test that always passes proves nothing.
- Keep tests small and named after the behaviour they check.

**Debugging loop**

1. **Reproduce.** Find the smallest input that fails. Run it yourself.
2. **Read the error.** Give the assistant the full message and the relevant code, not a summary.
3. **Form a hypothesis.** Ask for likely causes, then pick one to test.
4. **Check it.** Add a print, a log line or a test. Do not change code on a hunch.
5. **Fix narrowly.** Change as little as possible.
6. **Protect it.** Keep a test that failed before the fix and passes after.
7. **Run everything.** Confirm nothing else broke.

**Warning signs**

- The assistant changes several unrelated lines to fix one bug.
- It edits the test so the test passes instead of fixing the code.
- It suggests a fix without explaining the cause.

When you see these, stop and return to step 4.

**Say your reasoning aloud.** Interviewers want to hear what you suspect and what evidence would change your mind.

## Common mistakes

- Pasting an error and applying the first fix.
- Letting the assistant weaken tests to get a pass.
- Fixing symptoms and never finding the cause.
- Not re-running the full test suite.
- Debugging without a reproducible failing case.

## Follow-up questions

- "How would you debug a failure that only happens sometimes?"
- "What makes a good test case?"
- "When do you stop asking the assistant and read the code yourself?"

## Practice with real questions

- [Debugging questions](https://crackmlinterview.com/topic/debugging) give you code with faults to find.
- [Testing questions](https://crackmlinterview.com/topic/testing) practise writing cases that catch real bugs.
- [How to prepare for an AI coding interview](https://crackmlinterview.com/guides/how-to-prepare-ai-coding-interview) shows how to fit this loop into a timed round.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
