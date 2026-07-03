---
id: concept-citation-chain-fact-verification
type: concept
title: Citation-chain fact verification
aliases:
  - проверка фактов через цепочки цитирования
  - citation tracing
tags:
  - methodology
  - fact-verification
status: draft
updated: '2026-07-02'
source_ids: []
summary: >-
  Метод проверки научного утверждения путём прохода от статьи, где факт
  использован, к цитируемым источникам и потенциальному первоисточнику.
---
# Citation-chain fact verification

## Current understanding

Citation-chain fact verification is the project method for checking a specific scientific claim by following the citations attached to that claim until the agent either reaches a primary source or identifies a break, mismatch, or unsupported citation.

The unit of work is an atomic claim in context, not an entire article. A valid audit trail must preserve exact quotes, source locations, access status, and the reasoning behind the final verdict.

## Key distinctions

- **Primary verification**: the source directly reports the measurement, calculation, dataset, or original formulation.
- **Secondary verification**: the source repeats or synthesizes the fact but does not originate it.
- **Distortion**: the citation chain contains a relevant source, but the later article changes the number, scope, population, causality, or certainty.
- **Dead end**: the chain cannot continue because the source is inaccessible, lacks references, or does not identify the claimed basis.

## Supporting evidence

Project-local protocol: `docs/protocol.md`.
Agent procedure: `docs/agent-workflow.md`.

## Tensions / caveats

- A review or meta-analysis can be primary for a pooled estimate but secondary for facts about included primary studies.
- Abstract-only access is usually insufficient for high-confidence primary verification.
- Group citations require branch-by-branch checking; one relevant source does not automatically validate all sources in a citation cluster.

## Open questions

- Default maximum citation-chain depth for production runs.
- How to handle paywalled but bibliographically identifiable primary sources.
- Whether automated DOI/reference parsing should be implemented as code or kept as a manual agent procedure initially.

## Related pages

- `docs/protocol.md`
- `docs/source-policy.md`
- `docs/output-schema.md`
