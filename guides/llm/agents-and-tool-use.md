---
title: How to explain LLM agents and tool use in an ML interview
description: How to describe the agent loop, function calling, planning, memory and the main failure modes of LLM agents in an interview.
---

# How to explain LLM agents and tool use in an ML interview

An LLM agent is a loop. The model reads the state, decides on an action, usually a tool call, sees the result, and repeats until it stops. Interviewers want to hear that you control the loop: limits, validation, and clear stopping rules.

## What interviewers ask

- What is an LLM agent, and how does it differ from a single prompt?
- How does tool or function calling work?
- How would you design the tools an agent can use?
- How do you stop an agent from looping forever?
- When would you use a fixed workflow instead of an agent?
- How do you give an agent memory?
- How would you test and debug an agent?
- What can go wrong when an agent can take actions?

## A strong answer

Describe the loop first.

```
state = task + history
while not done and steps < limit:
    action = model(state, tool_schemas)
    if action is a tool call:
        result = run(validate(action))
        state += (action, result)
    else:
        done = True   # final answer
```

**Tool calling.** You describe each tool with a name, a purpose and an argument schema. The model emits a structured call. Your code validates the arguments, runs the tool, and returns the result as text. In a basic setup the model only emits a structured call. Your code, or a tool the provider hosts, runs it.

**Tool design.** Few, well-named tools with narrow purposes work better than many overlapping ones. Return concise, structured results with useful error messages, so the model can recover. Make tools idempotent where you can.

**Workflow versus agent.** If the steps are known ahead of time, write a fixed pipeline with model calls at specific points. It is cheaper, faster and easier to test. Use an agent when the next step depends on what earlier steps found.

**Planning and memory.** Some designs have the model write a plan first, then execute and revise it. Short-term memory is the context itself. Long-term memory is an external store the agent reads and writes, often through retrieval. Summarize old steps to keep the context small.

**Control.** Cap steps, tokens and cost. Require confirmation for irreversible actions. Run code and external calls in a sandbox. Log every step so a run can be replayed.

| Risk | Mitigation |
|---|---|
| Endless loops | Step and budget limits, repeated-action detection |
| Bad tool arguments | Schema validation, retry with the error message |
| Compounding errors | Checkpoints, verification steps, shorter chains |
| Harmful actions | Least privilege, human approval, sandboxing |
| Injected instructions in tool output | Treat results as data, not commands |

**Evaluation.** Judge the final outcome, and also the trajectory: right tools, sensible order, no wasted calls. Use a fixed set of tasks you can rerun.

## Common mistakes

- Giving the agent every tool and every permission up front.
- Letting the model decide when it is finished with no verification.
- Assuming a tool result is trustworthy. Retrieved or fetched text can contain instructions.
- Testing only the happy path. Tools time out, return empty results and fail.
- Using an agent where a three-step pipeline would be more reliable.

## Follow-up questions

- Each step is 95 percent reliable. How reliable is a ten-step run if steps are independent?
- How would you let the model call tools in parallel, and when is that unsafe?
- How do you keep the context from growing without bound?
- How do you make agent runs reproducible for debugging?
- When should a human be in the loop?

## Practice with real questions

- [Agent problems](https://crackmlinterview.com/topic/agents): reported questions about agent design.
- [LLM agent problems](https://crackmlinterview.com/topic/llm-agent): questions on loops, planning and tools.
- [Tool-use problems](https://crackmlinterview.com/topic/tool-use): focused on function calling and tool interfaces.
- [AI and LLM application round](https://crackmlinterview.com/fde/ai-applications): how tools and agents are tested in applied loops.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
