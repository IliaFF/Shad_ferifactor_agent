---
id: synthesis-fact-verification-protocol
type: synthesis
title: Fact verification protocol
aliases:
  - протокол проверки фактов
  - scientific claim verification protocol
tags:
  - methodology
  - protocol
status: draft
updated: '2026-07-02'
source_ids: []
summary: >-
  Проектный протокол оценки научных фактов через цитирование, статусы вердиктов
  и требования к аудиторскому следу.
---
# Fact verification protocol

## Current thesis

The project should treat scientific fact verification as a structured citation-chain audit: start from an atomic claim, identify the citation support attached to it, traverse cited sources, and assign a verdict only after comparing exact source wording against the original claim.

This protocol operationalizes [[concepts/citation-chain-fact-verification]] for repeatable case work.

## Why this seems true

The approach reduces common citation problems: unsupported citations, citation laundering through reviews, causal overstatement, scope drift, and numerical drift. It also makes negative findings auditable by preserving exact quotes and access status.

## Counterevidence / disagreement

No external validation cases have been run yet. Until test cases are completed, the protocol should be treated as a project design rather than an empirically validated workflow.

## Decision boundary

Use the protocol when the user provides a concrete claim from a scientific article and wants to know whether the article's citation trail supports it. Do not use it for broad literature reviews unless the broad question is decomposed into atomic claims.

## Unknowns

- Default maximum traversal depth.
- How to handle paywalled sources in production.
- Whether to automate reference extraction or keep initial runs manual/agentic.

## Related pages

- [[concepts/citation-chain-fact-verification]]
- `docs/protocol.md`
- `docs/agent-workflow.md`
