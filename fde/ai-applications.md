# FDE ai and llm application round

_Reviewed 2026-11-11._

**In short:** At AI companies the FDE loop often includes a round where you build or design a feature on top of a language model: extract fields from documents, answer questions over a corpus, or run an agent with tools. What separates strong candidates is not prompt tricks but engineering around the model: a precise output contract, a small labelled evaluation set built early, one change at a time measured against it, validation that catches bad outputs before they cause harm, and a clear rule for when a human takes over.

## What this round tests

- Turning a fuzzy task ("read these invoices") into an output contract a program can check: fields, types, allowed values, what to do when information is missing.
- Evaluation: building a labelled set early, choosing metrics that match the business risk, and knowing the limits of using a model as a judge.
- Iteration discipline: changing one thing at a time (instructions, examples, retrieval, decomposition into steps) and measuring each change.
- Guardrails: schema validation, consistency checks, untrusted input that tries to give the model instructions, and safe fallbacks.
- Production concerns: latency, cost per request, caching, rate limits, monitoring and feedback loops.

## FAQ

**Do I need machine learning theory for the AI application round?**

Less than for an ML engineer loop. You need to understand how models fail, how retrieval and evaluation work, and how to reason about cost and latency. Training theory rarely comes up unless the role is research-adjacent.

**Which model or framework should I use in a live exercise?**

Whatever the interviewer provides, or a plain API call you can explain. Frameworks can hide what is happening; interviewers usually prefer seeing the loop, the validation and the evaluation in your own code.

**How big should an evaluation set be?**

Big enough that the difference you care about is larger than the noise between runs: 50 to 200 cases is a common start, weighted towards the cases that matter most to the customer.

**Is prompt engineering still worth practising?**

Clear instructions, examples and structured outputs matter, but they are a small part of the round. Practise them inside an evaluation loop rather than on their own.

Full guide, with a worked example, follow-ups and scoring: [https://crackmlinterview.com/fde/ai-applications](https://crackmlinterview.com/fde/ai-applications)
