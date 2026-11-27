# FDE system design for customer deployments

_Reviewed 2026-11-11._

**In short:** FDE system design is not "design Twitter". The system runs inside a customer's world: their single sign-on, their network rules, their data residency, their system of record that you cannot change. Strong answers start from those constraints, define the contracts with existing systems, draw the data flow with idempotent writes, put permissions and audit at the centre, plan for partial failure and backfills, and end with a rollout the customer can operate. Size things with real arithmetic, not "it scales".

## What this round tests

- Designing under constraints you do not control: where the system may run (customer cloud account, on premises, your SaaS), which identity provider is used, what data may leave which region.
- Integrating with systems of record through their real interfaces: rate-limited APIs, nightly files, change feeds, webhooks that arrive twice or out of order.
- Security as a design input: authentication through the customer's single sign-on, authorisation that mirrors the source system's permissions, secrets, audit logs and personal data handling.
- Failure and recovery: retries, dead-letter queues, replays, backfills and reprocessing after a bug, without double effects.
- Operating it: rollout in stages, observability, cost, and what the customer's own team will run after you leave.
- For AI systems: retrieval and agent design with evaluation, grounding and guardrails, not only a model call.

## FAQ

**How is FDE system design different from a standard system design interview?**

Standard rounds usually let you assume a greenfield system you own. FDE rounds put the system inside a customer's environment, so identity, permissions, integration with systems you cannot change, data residency and rollout carry much more weight than raw scale.

**Do I need to know RAG and agents for this round?**

For AI-focused companies, usually yes: many reported design questions are assistants or pipelines around a model. Know retrieval, chunking, hybrid search, reranking, evaluation and permission-aware filtering well enough to make and defend choices.

**Should I name specific products?**

Name a category and the property you need ("a vector index that supports filtering during search"), and mention a product only as an example. Interviewers care about the property, and the customer may already have a standard.

**How much time should go to security?**

Enough to make it part of the design rather than an afterthought: often a quarter of the discussion for enterprise deployments. Show where authentication happens, how authorisation is derived and what is logged.

Full guide, with a worked example, follow-ups and scoring: [https://crackmlinterview.com/fde/system-design](https://crackmlinterview.com/fde/system-design)
