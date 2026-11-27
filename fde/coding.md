# FDE practical coding round

_Reviewed 2026-11-11._

**In short:** FDE coding rounds look less like puzzles and more like a day on site: read a sample of real-looking data, call an API that paginates and rate-limits, aggregate the result correctly, and fix someone else's bug. Interviewers want code that runs early, handles the boring edge cases (duplicates, time zones, money, retries) and is tested as you go. Clever algorithms matter less than correctness and a clean structure you can extend when the follow-up arrives.

## What this round tests

The two coding questions in our bank that were reported from FDE interviews are practical: call a REST API and use the result, and validate a form and append the rows to a table. The other reported questions on this page's list are similar work from engineering loops at FDE-hiring companies: query an endpoint and combine the results, parse logs or CSVs into a report, crawl linked resources, or find the bug in a small service. Two of them drop you into an existing multi-file codebase rather than a blank editor.

- Getting to running code fast, then improving it, rather than designing in your head for 20 minutes.
- Reading a data or API contract carefully: field types, nullability, pagination, error codes, units and time zones.
- Handling the edge cases real data has: duplicates, out-of-order records, malformed rows, partial failures, money and dates.
- Structure: small functions for fetch, parse, transform and output, so a follow-up ("now add caching", "now make it resumable") is a small change.
- Debugging code you did not write: reproduce, isolate, fix, and protect the fix with a test.

## FAQ

**Is FDE coding easier than a standard software engineering coding interview?**

It is different rather than easier. Algorithmic depth matters less, but the bar on correctness with messy data, API behaviour and code quality is high, and the problems are longer and more open-ended.

**Which language should I use?**

Python is the most common choice because data handling and HTTP are short to write. Use the language you are fastest and most correct in, unless the company asks for a specific one.

**Can I look things up during the interview?**

It varies by company and round, and is not something our reports pin down. Ask at the start what is allowed. Even when documentation or an assistant is allowed, explain what you are checking and why.

**Do I need to memorise LeetCode patterns?**

Know the basics well (hash maps, sorting, heaps, BFS and DFS, intervals, sliding windows), because they show up inside practical problems. Grinding hundreds of puzzles is a poor use of time for this role.

Full guide, with a worked example, follow-ups and scoring: [https://crackmlinterview.com/fde/coding](https://crackmlinterview.com/fde/coding)
