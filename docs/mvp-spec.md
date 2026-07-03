# Технический MVP

## Цель MVP

Сделать воспроизводимый технический прототип проверки факта из научной статьи через цепочку цитирования.

MVP должен принимать факт, локальный PDF и место факта в статье, вести case-файл, хранить локальные PDF источников, строить Mermaid-граф цитирования и выдавать финальный отчёт с рецензией второго агента.

## Scope

### Входит в MVP

- локальное хранение PDF в `sources/pdf/`;
- извлечённый текст / промежуточные артефакты в `sources/extracted/`;
- case-файл в `cases/`;
- финальный отчёт в `outputs/`;
- machine-readable YAML-блок результата;
- Mermaid-граф citation chain;
- reviewer workflow;
- ручной запрос к пользователю, если следующая статья недоступна.

### Не входит в MVP

- web UI;
- автоматический обход paywall;
- гарантированное скачивание всех DOI;
- полноценная база данных;
- массовая batch-проверка;
- автоматическое юридически сомнительное получение PDF.

## Директории

```text
sources/pdf/          локальные PDF статей
sources/extracted/    извлечённый текст, markdown, OCR, reference dumps
cases/                рабочие карточки проверок
outputs/              финальные отчёты и рецензии
examples/             демонстрационные кейсы
scripts/              будущие CLI/утилиты прототипа
wiki/                 долговременная wiki-память проекта
raw/                  immutable source packets llm-wiki
```

## Именование файлов

### PDF

```text
sources/pdf/<year>-<first-author>-<short-title>.pdf
```

Пример:

```text
sources/pdf/2020-smith-climate-risk.pdf
```

Если источник неизвестен:

```text
sources/pdf/unknown-source-01.pdf
```

### Case

```text
cases/<YYYY-MM-DD>-<short-slug>.md
```

### Output

```text
outputs/<case-id>-report.md
outputs/<case-id>-review.md
outputs/<case-id>-result.yaml
```

## MVP pipeline

```mermaid
flowchart TD
    A[User gives claim + local PDF + location] --> B[Create case file]
    B --> C[Extract exact claim context]
    C --> D[Identify citation candidates near claim]
    D --> E[Resolve cited reference]
    E --> F{PDF available locally?}
    F -- yes --> G[Read cited source]
    F -- no --> H[Ask user to provide PDF]
    H --> F
    G --> I{Claim supported?}
    I -- direct original data --> J[Mark primary-source candidate]
    I -- supported but cites earlier source --> K[Add next citation to chain]
    K --> E
    I -- not supported --> L[unsupported]
    I -- wording drift --> M[distorted]
    J --> N[Executor draft verdict]
    L --> N
    M --> N
    N --> O[Reviewer agent checks evidence]
    O --> P[Final report + YAML + Mermaid graph]
```

## Data model для case YAML

```yaml
case_id: string
claim: string
source_pdf: string
location: string
status: draft | in_progress | waiting_for_user_pdf | executor_done | reviewer_done | final
citation_nodes:
  - node_id: n0
    depth: 0
    title: string
    pdf_path: string | null
    source_type: article | review | meta_analysis | dataset | method | unknown
    claim_quote: string | null
    reference_used: string | null
    supports_claim: true | false | partial | unclear
    is_primary_candidate: true | false | null
citation_edges:
  - from: n0
    to: n1
    relation: cites_as_support | cites_background | cites_method | unclear
verdict:
  status: confirmed | distorted | unsupported | citation_dead_end | ambiguous | null
  confidence: low | medium | high | null
primary_source:
  found: true | false | null
  node_id: string | null
```

## Mermaid graph standard

Каждый case должен содержать граф в формате:

```mermaid
flowchart LR
    n0["n0: исходная статья"] -->|cites as support| n1["n1: cited source"]
    n1 -->|cites earlier| n2["n2: candidate primary source"]
```

Рекомендуемые статусы узлов:

```text
✅ primary/supports
🟡 secondary/partial
❌ no support
⚠️ distorted
⛔ inaccessible/dead end
❓ unclear
```

Пример подписи узла:

```text
n2["✅ n2 Smith 2010\nprimary data; number matches"]
```

## Definition of done для MVP

Прототип считается рабочим, если для одного тестового кейса есть:

- заполненный `cases/*.md`;
- минимум один локальный PDF в `sources/pdf/` или явно зафиксированный запрос к пользователю;
- Mermaid-граф цепочки;
- YAML-результат;
- отчёт исполнителя;
- рецензия второго агента;
- финальный статус из простой таксономии.
