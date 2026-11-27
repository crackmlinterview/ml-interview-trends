---
title: Working in an existing codebase with an AI assistant
description: How to read before editing, give an assistant the right context, keep diffs small and run tests when changing code you did not write.
---

# How do you work in an existing codebase with an AI assistant?

Read first, then change. Give the assistant the right context, keep each diff small, and run the tests after every change. Existing code has rules you must learn before you edit.

## What interviewers ask

- "Here is a small repository. Add this feature."
- "Where would you start reading?"
- "How do you give the assistant enough context?"
- "How do you keep your change from breaking other code?"
- "How do you decide what to leave alone?"

## A strong answer

**1. Read before editing.** Open the entry point and the code nearest to the task. Find how similar features are written. Note naming, error handling and test style. Ask the assistant to summarise a file, then confirm the summary yourself.

**2. Give useful context.** Some tools read a project file with notes on layout, commands and conventions. If the setup supports one, a short note helps. If not, paste what matters.

- The files and functions involved.
- The conventions to follow.
- The command that runs the tests.
- What must not change.

**3. Plan the change.** List the files you expect to touch. If the plan grows large, split it.

**4. Keep diffs small.** One logical change at a time. Small diffs are easy to review and easy to undo.

**5. Run the tests.** Run them before you start, to see the baseline. Run them after each change. Add a test for new behaviour.

**6. Review your own diff.** Read the full diff as a reviewer would. Remove unrelated edits, stray files and debug output.

**A short checklist**

| Step | Question |
|---|---|
| Read | Do I understand how this area works? |
| Plan | Which files will change, and why? |
| Edit | Is this the smallest change that works? |
| Test | Do old and new tests pass? |
| Review | Does the diff contain only what I intend? |

## Common mistakes

- Asking for a change before reading the surrounding code.
- Letting the assistant refactor unrelated files.
- Ignoring existing patterns and adding a new style.
- Skipping the baseline test run.
- Submitting a large diff you have not read.

## Follow-up questions

- "How do you handle a codebase with no tests?"
- "What do you do if the assistant suggests a pattern the codebase does not use?"
- "How would you split a large change into reviewable parts?"

## Practice with real questions

- [FDE coding round](https://crackmlinterview.com/fde/coding) describes practical coding tasks.
- [Refactoring questions](https://crackmlinterview.com/topic/refactoring) build the habit of safe, small changes.
- [Code reading questions](https://crackmlinterview.com/topic/code-reading) lists the reported questions tagged code reading.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
