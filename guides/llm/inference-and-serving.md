---
title: How to explain LLM inference and serving in an ML interview
description: KV cache, prefill versus decode, batching, quantization, and the latency versus throughput trade-off, explained for an ML interview.
---

# How to explain LLM inference and serving in an ML interview

Generating text is sequential: each new token depends on the previous ones. Serving is about making that fast and cheap. The key ideas are the KV cache, batching many requests, reducing numeric precision, and choosing between low latency per request and high throughput overall.

## What interviewers ask

- Why does generation get slower or more memory hungry with long contexts?
- What is a KV cache?
- What is the difference between prefill and decode?
- How does batching work for language models?
- What is quantization, and what does it cost in quality?
- Latency or throughput: how do you decide?
- How would you serve a model that does not fit on one GPU?

## A strong answer

**Two phases.** Prefill processes the whole prompt in parallel and produces the first token. Decode then produces one token at a time. Prefill tends to be limited by compute. Decode tends to be limited by memory bandwidth, because each step reads the model weights and the cache to produce a single token per sequence.

**KV cache.** In attention, the keys and values of earlier tokens do not change as generation proceeds. Store them, and each new step only computes the new token's query, key and value. This turns repeated recomputation into a lookup. The cost is memory: the cache grows with sequence length, number of layers, number of key and value heads, head size, and the number of concurrent sequences. Techniques that share key and value heads across query heads shrink it. Cache memory often limits how many requests fit at once.

**Batching.** Running several sequences together reuses each weight read across more tokens, which raises throughput. Static batching waits for the slowest sequence. Continuous batching adds and removes sequences at each step, so finished requests free their slot at once. Paged cache management reduces wasted memory from fragmentation.

**Quantization.** Store weights, and sometimes activations or the cache, in fewer bits, such as 8 or 4. Benefits: less memory, less bandwidth, and often faster decode. Cost: possible quality loss, larger for lower bit widths and for some layers. Evaluate on your own task before and after.

**Latency versus throughput.** Larger batches improve throughput and cost per token but make each request wait longer. Interactive products care about time to first token and per-token latency. Offline jobs care about total throughput. State which one the product needs, then tune batch size and hardware to it.

| Lever | Helps | Costs |
|---|---|---|
| KV cache | Decode speed | Memory |
| Bigger batches | Throughput | Per-request latency |
| Quantization | Memory, speed | Some quality risk |
| Prompt caching of shared prefixes | Prefill time | Cache memory |
| Parallelism across GPUs | Fits larger models | Communication overhead |

**Models that do not fit.** Split the model across devices, either by layers or by splitting each matrix operation. Both add communication cost. Quantization may also let it fit.

**Speculative decoding.** A small model drafts several tokens and the large model verifies them in one pass. Accepted tokens are produced faster, and the output distribution can be kept the same as the large model's.

## Common mistakes

- Saying decode is compute-bound. At small batch sizes it is usually memory-bound.
- Forgetting that the cache memory grows with every concurrent request.
- Treating quantization as free. Measure quality.
- Optimizing average latency and ignoring tail latency.
- Mixing up time to first token with time per output token.

## Follow-up questions

- Estimate the cache size for a given model shape and context length.
- Why does a long prompt increase time to first token but not each later token as much?
- How would you handle a mix of short and very long requests?
- What happens to throughput when you double the batch size?
- How do you reuse work across requests that share a prefix?

## Practice with real questions

- [Inference problems](https://crackmlinterview.com/topic/inference): reported questions on serving models.
- [Batching problems](https://crackmlinterview.com/topic/batching): practice the batching ideas in code and design form.
- [Latency problems](https://crackmlinterview.com/topic/latency): trade-offs and measurement.
- [ML system design guide](https://crackmlinterview.com/guides/how-to-prepare-ml-system-design-interview): where serving fits in a larger design.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
