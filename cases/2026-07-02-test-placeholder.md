# Case: test-placeholder

## Status

```yaml
case_id: 2026-07-02-test-placeholder
status: draft
purpose: "Тестовый технический кейс-заглушка для проверки структуры MVP до выбора реального научного факта."
```

## Input

```yaml
case_id: 2026-07-02-test-placeholder
claim: "TBD: пользователь выберет конкретный факт из научной статьи"
source_article:
  title: "TBD"
  doi: "TBD"
  url: "TBD"
  pdf_path: "sources/pdf/TBD.pdf"
  year: "TBD"
location:
  page: "TBD"
  section: "TBD"
  paragraph_or_quote: "TBD"
user_question: "Проверить, подтверждается ли факт цепочкой цитирования и найден ли первоисточник."
```

## Claim decomposition

- Fact type: `TBD: numeric | empirical | methodological | review | historical | other`
- Atomic claim(s):
  1. TBD
- Variables / entities:
  - TBD
- Required context:
  - population: TBD
  - time period: TBD
  - geography: TBD
  - measurement/unit: TBD

## Local files

| Role | Path | Status |
|---|---|---|
| Source article PDF | `sources/pdf/TBD.pdf` | waiting_for_user |
| Extracted text | `sources/extracted/2026-07-02-test-placeholder-source.md` | not_started |

## Citation candidates in source article

| Ref ID | Citation text | Why relevant | Source type | Access |
|---|---|---|---|---|
| TBD | TBD | TBD | unknown | waiting_for_user |

## Citation chain YAML

```yaml
citation_nodes:
  - node_id: n0
    depth: 0
    title: "TBD source article"
    pdf_path: "sources/pdf/TBD.pdf"
    source_type: article
    claim_quote: null
    reference_used: null
    supports_claim: unclear
    is_primary_candidate: null
citation_edges: []
```

## Citation graph

```mermaid
flowchart LR
    n0["❓ n0 исходная статья\nTBD claim location"]
```

## Citation chain

| Depth | Source | Source type | Exact supporting text | Next citation | Assessment |
|---:|---|---|---|---|---|
| 0 | исходная статья | article | TBD | TBD | исходный факт ещё не извлечён |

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
status: null
confidence: null
primary_source:
  found: null
  is_primary_for_claim: null
  citation: ""
```

## Reviewer check

```yaml
reviewer_agent_used: false
reviewer_verdict: null
reviewer_notes: "Рецензия будет выполнена после отчёта исполнителя."
```

## Remaining uncertainty

- Не выбран реальный факт.
- Не загружен PDF исходной статьи.
- Не определены релевантные ссылки рядом с утверждением.
