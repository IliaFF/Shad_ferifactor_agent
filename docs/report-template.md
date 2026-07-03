# Fact verification report: <case-id>

## 1. Claim

```yaml
claim: ""
source_pdf: "sources/pdf/..."
location: ""
```

## 2. Verdict

```yaml
verdict:
  status: confirmed | distorted | unsupported | citation_dead_end | ambiguous
  confidence: low | medium | high
  summary: ""
primary_source:
  found: true | false
  is_primary_for_claim: true | false | null
  node_id: ""
  citation: ""
```

## 3. Citation graph

```mermaid
flowchart LR
    n0["n0 исходная статья"] -->|cites as support| n1["n1 источник"]
```

## 4. Citation chain table

| Depth | Node | Source | Access | Quote | Assessment |
|---:|---|---|---|---|---|
| 0 | n0 |  | full_text |  | исходный факт |
| 1 | n1 |  |  |  |  |

## 5. Comparison

| Dimension | Match? | Notes |
|---|---|---|
| Number | yes/no/n/a |  |
| Unit | yes/no/n/a |  |
| Population | yes/no/n/a |  |
| Time period | yes/no/n/a |  |
| Geography | yes/no/n/a |  |
| Causality/modality | yes/no/n/a |  |
| Uncertainty preserved | yes/no/n/a |  |

## 6. Executor reasoning

Краткое объяснение, почему выбран такой статус.

## 7. Reviewer result

```yaml
reviewer_verdict: agrees | disagrees | needs_revision
critical_issues: []
minor_issues: []
required_changes: []
```

## 8. Remaining uncertainty

- ...
