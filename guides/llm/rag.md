---
title: How to explain RAG in an ML interview
description: How to describe retrieval-augmented generation: chunking, embeddings, retrieval, reranking, grounding, and how to evaluate each stage.
---

# How to explain RAG in an ML interview

Retrieval-augmented generation gives a language model relevant documents at query time, so it can answer from your data instead of from memory alone. A good answer covers the whole pipeline, names the failure modes of each stage, and says how you would measure retrieval and generation separately.

## What interviewers ask

- Walk me through a RAG pipeline end to end.
- How do you choose a chunking strategy?
- Dense, sparse or hybrid retrieval: when would you use each?
- Why add a reranker, and where does it sit?
- How do you reduce hallucinations in a RAG system?
- How would you evaluate a RAG system?
- When would you fine-tune instead of using RAG?
- How do you handle access control on retrieved documents?

## A strong answer

Split the system into an offline path and an online path.

```
Offline: documents -> clean -> chunk -> embed -> index (+ metadata)
Online:  query -> (rewrite) -> retrieve top-k -> (rerank) -> build prompt -> generate -> cite
```

**Chunking.** Chunks must be small enough to be specific and large enough to be self-contained. Splitting on document structure (headings, paragraphs) usually beats fixed character counts. Overlap helps when ideas span boundaries. Keep metadata such as source, section and date with each chunk.

**Retrieval.** Dense retrieval embeds the query and chunks, then finds nearest neighbors, often with an approximate index. It handles paraphrase. Sparse retrieval such as BM25 matches exact terms, which helps with identifiers, names and rare words. Hybrid retrieval combines both, for example by merging rankings.

**Reranking.** A first stage retrieves a broad candidate set cheaply. A cross-encoder reads the query and each candidate together and rescores them. It is more accurate but slower, so you apply it to a short list.

**Generation.** Put the retrieved text in the prompt, tell the model to answer only from it, and ask for citations. Say what the model should do when the context lacks the answer.

**Evaluation.** Measure the stages separately.

| Stage | What to measure |
|---|---|
| Retrieval | Recall at k, mean reciprocal rank, whether the gold passage appears |
| Generation | Faithfulness to the context, answer correctness, citation accuracy |
| End to end | Task success on a labeled set, latency, cost |

If retrieval recall is low, no prompt change will fix the answers. Check that first.

**RAG versus fine-tuning.** RAG suits knowledge that changes, must be cited, or must respect per-user permissions. Fine-tuning suits changing style, format or behavior. They are not exclusive.

**Access control.** Filter by permission at retrieval time, using metadata filters, not after generation.

## Common mistakes

- Treating RAG as only a vector database. Chunking, query handling and evaluation matter as much.
- Evaluating only the final answer, so you cannot tell whether retrieval or generation failed.
- Using one similarity metric or embedding model without checking it on your own queries.
- Stuffing too many chunks into the prompt. More context can bury the relevant passage.
- Ignoring stale or duplicate documents in the index.

## Follow-up questions

- A user asks a question that needs two documents. How do you retrieve both?
- How do you keep the index fresh when documents change?
- What do you do when the top result is relevant but the model ignores it?
- How would you handle tables, code or PDFs with complex layout?
- How do you decide k?

## Practice with real questions

- [RAG system design guide](https://crackmlinterview.com/guides/rag-system-design-interview-guide): a full design walkthrough in interview format.
- [RAG problems](https://crackmlinterview.com/topic/rag): reported questions that involve retrieval-augmented systems.
- [Retrieval problems](https://crackmlinterview.com/topic/retrieval): questions on ranking and search that feed the retrieval stage.
- [AI and LLM application round](https://crackmlinterview.com/fde/ai-applications): how RAG shows up in applied-engineering loops.

_Part of [ML Interview Trends](../../README.md). Real reported interview questions, updated weekly: [Crack ML Interview](https://crackmlinterview.com)._
