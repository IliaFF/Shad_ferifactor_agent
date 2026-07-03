# Case: <short-title>

## Input

```yaml
case_id: YYYY-MM-DD-short-title
claim: ""
source_article:
  title: ""
  doi: ""
  url: ""
  pdf_path: ""
  year: ""
location:
  page: ""
  section: ""
  paragraph_or_quote: ""
user_question: "Что именно нужно проверить?"
```

## Claim decomposition

- Fact type: `numeric | empirical | methodological | review | historical | other`
- Atomic claim(s):
  1. ...
- Variables / entities:
  - ...
- Required context:
  - population:
  - time period:
  - geography:
  - measurement/unit:

## Citation candidates in source article

| Ref ID | Citation text | Why relevant | Source type | Access |
|---|---|---|---|---|
|  |  |  |  |  |

## Citation chain

| Depth | Source | Source type | Exact supporting text | Next citation | Assessment |
|---:|---|---|---|---|---|
| 0 | исходная статья | article |  |  |  |
| 1 |  |  |  |  |  |

## Comparison checklist

- [ ] Число совпадает
- [ ] Единицы измерения совпадают
- [ ] Популяция совпадает
- [ ] Период совпадает
- [ ] Контекст совпадает
- [ ] Не усилена причинность
- [ ] Не потеряны ограничения / uncertainty
- [ ] Не выдана подгруппа за общий результат

## Verdict

```yaml
status: confirmed | distorted | unsupported | citation_dead_end | ambiguous
confidence: low | medium | high
primary_source:
  found: true | false
  is_primary_for_claim: true | false | null
  citation: ""
```

## Explanation

Краткое объяснение вердикта.

## Reviewer check

```yaml
reviewer_agent_used: true | false
reviewer_verdict: agrees | disagrees | needs_revision | null
reviewer_notes: ""
```

## Remaining uncertainty

Что не удалось проверить и почему.
