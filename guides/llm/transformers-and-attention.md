---
title: How to explain transformers and attention in an ML interview
description: A clear way to explain self-attention, multi-head attention, positional information and the cost of attention in an ML interview.
---

# How to explain transformers and attention in an ML interview

A transformer is a stack of blocks. Each block mixes information across positions with attention, then transforms each position with a feed-forward network. Attention lets every token read from other tokens, weighted by learned similarity. Lead with that, then go into the math.

## What interviewers ask

- Explain self-attention step by step.
- Why do we divide by the square root of the key dimension?
- What does multi-head attention add over a single head?
- How does a transformer know token order?
- What is the time and memory cost of attention in the sequence length?
- What is the difference between an encoder block and a decoder block?
- Why is a causal mask needed, and how do you apply it?
- Implement scaled dot-product attention in NumPy or PyTorch.

## A strong answer

Start from the single-head formula. Each input vector is projected into a query, a key and a value.

```
scores  = Q K^T / sqrt(d_k)
weights = softmax(scores)      # row-wise, over the keys
output  = weights V
```

Say what each part does. The query asks, the key advertises, the value carries the content. The softmax turns scores into a distribution over positions. The output is a weighted average of values.

**Why the scaling.** If query and key entries have roughly unit variance, a dot product over `d_k` dimensions has variance that grows with `d_k`. Large scores push softmax into regions with tiny gradients. Dividing by `sqrt(d_k)` keeps the scale stable.

**Multi-head attention.** Run several attention operations in parallel on lower-dimensional projections, then concatenate and project back. Different heads can attend to different relations. The total compute is similar to one wide head.

**Order.** Attention itself ignores token order. Order comes from positional information: learned absolute embeddings, sinusoidal encodings, or relative schemes such as rotary embeddings. Name one and say how it enters the model.

**Masks.** A decoder uses a causal mask: set scores for future positions to negative infinity before the softmax. Padding masks hide padded tokens the same way.

**The block.** A typical block is attention, a residual connection, normalization, then a position-wise feed-forward network with another residual and normalization. Say whether normalization comes before or after each sublayer, since both variants exist.

| Question | Answer |
|---|---|
| Compute of attention | Quadratic in sequence length |
| Memory of the score matrix | Quadratic in sequence length |
| Compute of the feed-forward layer | Linear in sequence length |
| Parallelism in training | Across positions, unlike a recurrent network |

**Variants.** Encoder-only models attend in both directions. Decoder-only models use a causal mask and generate left to right. Encoder-decoder models add cross-attention from the decoder to encoder outputs.

## Common mistakes

- Forgetting the softmax axis. It runs over the keys, so each row of weights sums to one.
- Saying attention is "linear in length". The score matrix is quadratic.
- Explaining positional encodings as optional. Without them, the model sees a bag of tokens.
- Mixing up where the mask goes. It is applied to scores before the softmax, not to the output.
- Describing heads as independent models. They share the input and are combined by an output projection.

## Follow-up questions

- How does grouped or multi-query attention change the number of key and value heads, and why?
- How would you reduce the quadratic cost for long inputs?
- What changes between training and generation for a decoder?
- Why use layer normalization instead of batch normalization in a transformer?
- Where do the parameters of a transformer block mostly live?

## Practice with real questions

- [Implement attention from scratch](https://crackmlinterview.com/guides/how-to-implement-attention-from-scratch-interview): a step-by-step walkthrough of the code interviewers ask for.
- [Transformer vs RNN questions](https://crackmlinterview.com/guides/transformer-vs-rnn-interview-questions): covers the comparison follow-ups.
- [Attention problems](https://crackmlinterview.com/topic/attention): reported questions tagged with attention.
- [Transformer problems](https://crackmlinterview.com/topic/transformer): reported questions on full transformer components.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
