# Архитектура программы SHAD Fact Verification

Этот документ описывает текущую архитектуру технического прототипа и точки расширения для дальнейшей разработки.

Проект решает задачу: **проверить конкретный факт из научной статьи через цепочку цитирования и найти самый ранний первичный источник, где этот факт был установлен или измерен**.

---

## 1. Главная идея системы

Система не должна просто отвечать «факт верен / неверен». Она должна строить проверяемую трассу:

```text
факт из статьи
→ место факта в PDF
→ ссылка рядом с фактом
→ цитируемая статья
→ её источник, если она вторичная
→ самый ранний первоисточник / искажение / тупик
→ финальный verdict
→ reviewer-аудит
```

Каждый результат должен быть воспроизводимым: другой исследователь должен открыть case-файл, PDF, извлечённый текст, Mermaid-граф и отчёт, чтобы понять, почему вынесен именно такой вердикт.

---

## 2. Текущий формат проекта

Проект сейчас — это **agent-assisted technical MVP**:

- пользователь работает через `pi/chat`;
- Python-скрипт `scripts/factverify.py` ведёт структуру файлов;
- агент-исполнитель читает PDF, вызывает MCP и заполняет case;
- агент-рецензент проверяет вывод;
- финальные артефакты сохраняются в `outputs/`.

То есть сейчас это не полностью автономная программа, а связка:

```text
pi/chat + Python helper + MCP tools + local Markdown/YAML storage + reviewer agent
```

---

## 3. Директории проекта

```text
SHAD/
├── README.md
├── requirements.txt
├── scripts/
│   └── factverify.py
├── docs/
│   ├── architecture.md
│   ├── architecture-visualization.md
│   ├── benchmark-landscape.md
│   ├── mvp-spec.md
│   ├── protocol.md
│   ├── prototype-usage.md
│   ├── reviewer-workflow.md
│   └── program-architecture.md
├── sources/
│   ├── pdf/
│   │   └── *.pdf
│   └── extracted/
│       ├── *.md
│       └── *.json
├── cases/
│   ├── <case-id>.yaml
│   └── <case-id>.md
├── outputs/
│   ├── <case-id>-report.md
│   └── <case-id>-result.yaml
├── wiki/
├── raw/
└── meta/
```

### Назначение директорий

| Директория | Назначение |
|---|---|
| `sources/pdf/` | Локальное хранилище PDF-источников. |
| `sources/extracted/` | Извлечённый текст PDF и JSON-статистика extraction. |
| `cases/` | Рабочее состояние проверки: YAML + Markdown с Mermaid-графом. |
| `outputs/` | Финальные отчёты и machine-readable YAML-результаты. |
| `docs/` | Методология, архитектура, правила, workflow. |
| `scripts/` | Код технического прототипа. |
| `wiki/`, `raw/`, `meta/` | `llm-wiki`: долговременная проектная память и журнал событий. |

---

## 4. Основной pipeline

```mermaid
flowchart TD
    A[User: claim + PDF + location] --> B[pi/chat]
    B --> C[factverify.py init-case]
    C --> D[cases/case-id.yaml + .md]
    B --> E[sources/pdf/article.pdf]
    E --> F[factverify.py extract-pdf]
    F --> G[sources/extracted/article.md + .json]
    G --> H[Executor Agent]
    D --> H
    H --> I[MCP tools]
    I --> J[Resolve citations / DOI / PDFs / citation graph]
    J --> H
    H --> K[factverify.py add-node]
    K --> D
    H --> L[factverify.py render-report]
    L --> M[outputs/report.md + result.yaml]
    M --> N[Reviewer Agent]
    N --> O{critical issues?}
    O -- yes --> H
    O -- no --> P[Final status]
```

---

## 5. Компоненты системы

### 5.1 Chat Intake

Пользователь передаёт в чат:

```yaml
claim: "проверяемый факт"
pdf: "путь к PDF"
location: "страница / раздел / абзац / таблица"
expected_context: "что именно проверить"
```

В текущем прототипе `pi/chat` остаётся главным интерфейсом. CLI не является пользовательским интерфейсом, он используется агентом как технический helper.

---

### 5.2 `scripts/factverify.py`

Главный программный модуль MVP.

Он отвечает за:

1. создание case-файлов;
2. копирование PDF в проект;
3. извлечение текста из PDF;
4. добавление узлов citation chain;
5. генерацию Markdown-отчёта;
6. генерацию YAML-результата;
7. Mermaid-граф в case/report.

#### Команды

```bash
./scripts/factverify.py init-case ...
./scripts/factverify.py extract-pdf ...
./scripts/factverify.py add-node ...
./scripts/factverify.py render-report ...
```

#### Внутренние функции

| Функция | Назначение |
|---|---|
| `slugify()` | Создаёт безопасный slug для case-id. |
| `read_yaml()` / `write_yaml()` | Чтение/запись YAML case-файлов. |
| `case_paths()` | Возвращает пути `cases/<id>.yaml` и `cases/<id>.md`. |
| `copy_pdf_to_project()` | Копирует PDF в `sources/pdf/`. |
| `extract_pages()` | Извлекает текст из PDF через PyMuPDF или pypdf. |
| `make_case_markdown()` | Генерирует Markdown-версию case. |
| `mermaid_graph()` | Строит Mermaid-граф citation chain. |
| `command_init_case()` | Создаёт новый case. |
| `command_extract_pdf()` | Извлекает текст и stats из PDF. |
| `command_add_node()` | Добавляет/обновляет citation node. |
| `command_render_report()` | Генерирует финальный report/result. |

---

### 5.3 Case Workspace

Каждый case представлен двумя файлами:

```text
cases/<case-id>.yaml
cases/<case-id>.md
```

`YAML` — источник истины для программы.  
`Markdown` — человекочитаемое представление с Mermaid-графом.

Пример case-id:

```text
2026-07-02-higgs-125-discovery
```

---

### 5.4 PDF Extraction Layer

PDF хранится здесь:

```text
sources/pdf/<file>.pdf
```

Извлечённый текст:

```text
sources/extracted/<file>.md
```

Статистика extraction:

```text
sources/extracted/<file>.json
```

Пример JSON:

```yaml
pdf: sources/pdf/1207.7235.pdf
pages: 42
total_chars: 105033
empty_pages: [2]
needs_ocr: false
extracted_path: sources/extracted/1207.7235.md
```

Если `needs_ocr: true`, значит текущий extraction не даёт достаточно текста, и в будущем нужен OCR-модуль.

---

### 5.5 Executor Agent

Исполнитель — это агент, который проводит основную проверку.

Он делает:

1. находит точную цитату исходного факта;
2. определяет, какие ссылки относятся к этому факту;
3. через MCP ищет DOI, PDF, citation graph;
4. читает цитируемые источники;
5. если источник вторичный — идёт глубже;
6. заполняет citation nodes;
7. выносит предварительный verdict;
8. запускает рецензента.

Исполнитель не должен делать вывод по названию статьи или metadata, если нужен полный текст.

---

### 5.6 MCP Research Layer

Подключённые MCP-серверы:

| MCP server | Назначение |
|---|---|
| `papersflow` | Citation graph, citation verification, related papers. |
| `paper-search-scihub` | DOI lookup, CrossRef, arXiv, PubMed, OpenAlex, PDF fallback. |
| `wiley-scholar-gateway` | Full-text semantic academic search. |

Важное правило:

> MCP-результаты — это подсказки для поиска, а не финальное доказательство.

Финальное доказательство должно быть цитатой из полного текста или явно отмечено как `metadata_only` / `abstract_only`.

---

### 5.7 Citation Chain Model

Citation chain состоит из узлов и рёбер.

#### Узел

```yaml
citation_nodes:
  - node_id: n1
    depth: 1
    title: "Observation of a new boson at a mass of 125 GeV with the CMS experiment at the LHC"
    doi: "10.1016/j.physletb.2012.08.021"
    pdf_path: "sources/pdf/1207.7235.pdf"
    source_type: "primary_experimental_article"
    access_status: "full_text"
    claim_quote: "точная цитата"
    supports_claim: true
    is_primary_candidate: true
    assessment: "почему источник подтверждает факт"
```

#### Ребро

```yaml
citation_edges:
  - from: n0
    to: n1
    relation: "ref2 primary observation"
```

#### Mermaid-граф

```mermaid
flowchart LR
    n0["исходная статья"] -->|ref2 primary observation| n1["CMS 2012"]
```

---

### 5.8 Verdict Engine

Текущая таксономия простая:

| Verdict | Когда использовать |
|---|---|
| `confirmed` | Факт подтверждён найденным источником. |
| `distorted` | Источник связан с фактом, но формулировка искажена. |
| `unsupported` | Цитируемый источник не подтверждает факт. |
| `citation_dead_end` | Дальше нельзя идти: нет доступа, нет ссылки, нужен PDF. |
| `ambiguous` | Доказательства противоречивы или недостаточны. |

Отдельно хранится первоисточник:

```yaml
primary_source:
  found: true
  is_primary_for_claim: true
  node_id: "n1+n2"
  citation: "..."
```

Это важно: `confirmed` и `primary_source.found` — разные вопросы.

Факт может быть подтверждён, но первоисточник ещё не найден.

---

### 5.9 Reviewer Agent

Рецензент проверяет работу исполнителя.

Он обязан проверить:

- правильно ли понят исходный факт;
- есть ли точная цитата из исходной статьи;
- релевантна ли выбранная ссылка;
- подтверждает ли источник claim;
- не пропущена ли более ранняя ссылка;
- не перепутан ли обзор с первичным источником;
- корректен ли verdict;
- не завышена ли уверенность.

Формат review:

```yaml
review:
  reviewer_agent_used: true
  reviewer_verdict: agrees | disagrees | needs_revision
  confidence: high
  critical_issues: []
  minor_issues: []
  missed_sources_or_links: []
  verdict_assessment: "..."
  required_changes: []
```

Кейс считается закрытым только если:

```yaml
reviewer_verdict: agrees
critical_issues: []
```

---

## 6. Data model текущего case YAML

Текущая схема не валидируется строго, но фактически выглядит так:

```yaml
case_id: string
created_at: ISO datetime
updated_at: ISO datetime
status: draft | in_progress | waiting_for_user_pdf | executor_done | final
claim: string
expected_context: string | null
source_article:
  title: string | null
  doi: string | null
  url: string | null
  year: string | null
  pdf_path: string | null
location: string
claim_decomposition:
  fact_type: string
  atomic_claims: [string]
  variables_or_entities: [string]
  required_context: object
citation_candidates:
  - ref_id: string
    citation: string
    why_relevant: string
    source_type: string
    access: string
citation_nodes:
  - node_id: string
    depth: integer
    title: string
    doi: string | null
    url: string | null
    pdf_path: string | null
    source_type: string
    access_status: full_text | abstract_only | metadata_only | inaccessible | waiting_for_user
    claim_quote: string | null
    reference_used: string | null
    supports_claim: true | false | partial | unclear
    is_primary_candidate: true | false | null
    assessment: string
    graph_note: string | null
citation_edges:
  - from: string
    to: string
    relation: string
verdict:
  status: confirmed | distorted | unsupported | citation_dead_end | ambiguous | null
  confidence: low | medium | high | null
  summary: string | null
primary_source:
  found: true | false | null
  is_primary_for_claim: true | false | null
  node_id: string | null
  citation: string | null
review:
  reviewer_agent_used: boolean
  reviewer_verdict: agrees | disagrees | needs_revision | null
  confidence: low | medium | high | null
  critical_issues: [string]
  minor_issues: [string]
  missed_sources_or_links: [string]
  verdict_assessment: string | null
  required_changes: [string]
remaining_uncertainty:
  - string
mcp_context:
  recommended_tools: [string]
  notes: [string]
```

---

## 7. Статусы case

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> in_progress
    in_progress --> waiting_for_user_pdf
    waiting_for_user_pdf --> in_progress
    in_progress --> executor_done
    executor_done --> needs_revision
    needs_revision --> in_progress
    executor_done --> final
    final --> [*]
```

| Статус | Значение |
|---|---|
| `draft` | Case создан, но проверка ещё не начата. |
| `in_progress` | Агент проверяет факт. |
| `waiting_for_user_pdf` | Нужен PDF, которого нет. |
| `executor_done` | Исполнитель вынес предварительный verdict. |
| `needs_revision` | Reviewer нашёл critical issues. |
| `final` | Reviewer согласился, case закрыт. |

---

## 8. Текущие успешные тестовые кейсы

### 8.1 ε-Fe₂O₃ crystal structure

Файл:

```text
cases/2026-07-02-s41467-018-06966-9.yaml
```

Факт:

```text
ε-Fe2O3 имеет орторомбическую структуру Pna21 / Pna2₁, No. 33, Z=8,
с тремя octahedral FeO6 и одним tetrahedral FeO4 site.
```

Результат:

```yaml
verdict: confirmed
confidence: high
primary_source.found: true
```

Вывод:

- самый ранний найденный источник структурной модели: Tronc et al. 1998;
- дефинитивные кристаллографические детали: Kelm & Mader 2005.

### 8.2 Higgs boson discovery / 125 GeV

Файл:

```text
cases/2026-07-02-higgs-125-discovery.yaml
```

Факт:

```text
Бозон Хиггса был обнаружен в 2012 году, его масса около 125 GeV.
```

Результат:

```yaml
verdict: confirmed
confidence: high
primary_source.found: true
```

Вывод:

- ATLAS 2012 и CMS 2012 являются первичными экспериментальными статьями;
- формулировка «около 125 GeV» корректна;
- формулировка «ровно 125 GeV» была бы искажением из-за uncertainty.

---

## 9. Критерий успеха программы

Case считается успешным, если выполнено всё:

1. Есть атомарный проверяемый факт.
2. Есть точная цитата из исходной статьи.
3. Есть релевантная citation chain.
4. Для каждого узла указан `access_status`.
5. Ключевые источники проверены по полному тексту или явно помечены как недоступные.
6. Есть Mermaid-граф.
7. Есть YAML-результат.
8. Есть Markdown-отчёт.
9. Verdict соответствует доказательствам.
10. `primary_source` корректно отделён от общего подтверждения.
11. Reviewer дал `agrees` и `critical_issues: []`.

---

## 10. Известные ограничения текущего прототипа

### 10.1 Нет строгой schema validation

Сейчас YAML-структура не валидируется через Pydantic/JSON Schema.

Риск:

- разные case могут иметь несовместимые поля;
- agent может случайно записать неправильный тип.

Улучшение:

- добавить `schemas/case.schema.json`;
- добавить `schemas/result.schema.json`;
- валидировать перед `render-report`.

### 10.2 Нет автоматического reference parsing из PDF

Сейчас агент вручную определяет, какая ссылка относится к факту.

Улучшение:

- парсер bibliography;
- mapping `[1]` → reference entry;
- извлечение citation contexts вокруг claim.

### 10.3 Нет OCR

Если PDF сканированный, extraction может быть пустым.

Улучшение:

- добавить OCR fallback через Tesseract или OCRmyPDF;
- сохранять OCR-слой в `sources/extracted/`.

### 10.4 Нет полноценного graph database

Сейчас граф хранится в YAML и Mermaid.

Улучшение:

- добавить SQLite;
- таблицы `cases`, `sources`, `claims`, `citation_nodes`, `citation_edges`, `verdicts`;
- экспорт в Mermaid/GraphML.

### 10.5 Нет автоматического reviewer enforcement

Сейчас reviewer запускается агентом вручную.

Улучшение:

- команда `review-case`;
- case не может стать `final` без review block.

### 10.6 Нет batch mode

Сейчас один case = один факт.

Улучшение:

- batch-файл claims;
- очередь проверок;
- aggregate benchmark metrics.

---

## 11. Рекомендуемая дорожная карта улучшений

### Stage 1 — Сделать MVP устойчивым

- [ ] Добавить JSON Schema / Pydantic-модели.
- [ ] Добавить команду `validate-case`.
- [ ] Добавить команду `list-cases`.
- [ ] Добавить команду `set-verdict` вместо ручного редактирования YAML.
- [ ] Исправить/улучшить Markdown report template.

### Stage 2 — Автоматизировать PDF/reference workflow

- [ ] Извлекать references section.
- [ ] Парсить numbered references.
- [ ] Находить citation markers около claim.
- [ ] Автоматически предлагать candidate references.
- [ ] Автоматически проверять DOI через MCP.

### Stage 3 — Улучшить citation-chain traversal

- [ ] Добавить очередь `pending_sources`.
- [ ] Добавить depth/branch model.
- [ ] Добавить статусы веток: `open`, `closed_primary`, `closed_dead_end`, `closed_unsupported`.
- [ ] Добавить поддержку групповых ссылок `[1–5]`.

### Stage 4 — Reviewer automation

- [ ] Команда `prepare-review`.
- [ ] Команда `apply-review`.
- [ ] Блокировка `final`, если есть critical issues.
- [ ] Отдельный `outputs/<case-id>-review.md`.

### Stage 5 — Benchmark suite

- [ ] Собрать 15–30 gold cases.
- [ ] Метрики: verdict accuracy, primary-source accuracy, quote accuracy, chain completeness.
- [ ] Отчёт `outputs/benchmark-summary.md`.

### Stage 6 — UI / визуализация

- [ ] Генерировать standalone HTML для каждого отчёта.
- [ ] Отдельный интерактивный citation graph.
- [ ] Фильтры по статусам узлов.
- [ ] Кнопки: open PDF, open extracted text, open DOI.

---

## 12. Предлагаемые будущие команды

```bash
./scripts/factverify.py validate-case <case-id>
./scripts/factverify.py list-cases
./scripts/factverify.py show-case <case-id>
./scripts/factverify.py find-claim <case-id> --query "..."
./scripts/factverify.py parse-references <pdf>
./scripts/factverify.py suggest-citations <case-id>
./scripts/factverify.py resolve-doi <case-id> --ref-id 12
./scripts/factverify.py set-verdict <case-id> --status confirmed --confidence high
./scripts/factverify.py prepare-review <case-id>
./scripts/factverify.py export-html <case-id>
```

---

## 13. Архитектурные принципы для дальнейшей разработки

### 13.1 Evidence first

Ни один verdict не должен появляться без evidence quote.

### 13.2 Metadata is not proof

DOI, title, abstract и MCP search result не равны проверке факта. Они могут быть candidate evidence, но не final evidence, если вопрос требует полного текста.

### 13.3 Primary source is claim-specific

«Первичный источник» определяется не по статье вообще, а по конкретному факту.

Одна статья может быть:

- первичной для одного факта;
- вторичной для другого;
- background source для третьего.

### 13.4 Earliest source matters

Если пользователь просит первоисточник, агент должен искать самый ранний источник, где факт установлен, а не просто любой источник, который подтверждает факт.

### 13.5 Reviewer can block final status

Если reviewer нашёл critical issue, case не должен становиться `final`.

### 13.6 Every artifact must be reproducible

Все PDF, extracted text, YAML, report и graph должны лежать локально в проекте.

---

## 14. Что нужно следующему разработчику знать

1. Главный код сейчас в `scripts/factverify.py`.
2. Главная схема данных сейчас в `cases/*.yaml`, но формально ещё не вынесена в отдельную schema.
3. Отчёты генерируются из `command_render_report()`.
4. Mermaid-граф генерируется из `citation_nodes` и `citation_edges`.
5. PDF extraction использует PyMuPDF, fallback — pypdf.
6. MCP не вызывается из Python-кода напрямую; MCP вызывается агентом из `pi/chat`.
7. Следующий большой шаг — сделать parser/validator и уменьшить ручное редактирование YAML.

---

## 15. Минимальная схема улучшенного будущего дизайна

```mermaid
flowchart TB
    UI[pi/chat or future Web UI]
    API[FactVerify Core API]
    DB[(SQLite optional)]
    FS[Markdown/YAML/PDF file storage]
    PDF[PDF/OCR pipeline]
    REF[Reference parser]
    MCP[MCP adapters]
    EXEC[Executor agent]
    REV[Reviewer agent]
    REP[Report renderer]

    UI --> API
    API --> FS
    API --> DB
    API --> PDF
    PDF --> REF
    REF --> MCP
    MCP --> EXEC
    EXEC --> API
    API --> REV
    REV --> API
    API --> REP
    REP --> FS
```

Главный принцип будущей версии: отделить **core data operations** от **agent reasoning**.

- Core должен создавать, валидировать и обновлять case.
- Agent должен принимать исследовательские решения.
- Reviewer должен проверять доказательную логику.

---

## 16. Резюме

Текущий прототип уже доказывает работоспособность идеи:

- PDF кладутся локально;
- текст извлекается;
- case создаётся;
- MCP помогает найти первичные источники;
- citation chain хранится как YAML + Mermaid;
- отчёт генерируется;
- reviewer проверяет вывод;
- два тестовых кейса успешно закрыты.

Для превращения прототипа в более устойчивую программу нужны прежде всего:

1. schema validation;
2. reference parser;
3. улучшенный state machine;
4. reviewer enforcement;
5. HTML-визуализация case;
6. benchmark suite.
