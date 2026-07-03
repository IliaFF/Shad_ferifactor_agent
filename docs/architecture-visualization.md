# Визуализация архитектуры проекта SHAD Fact Verification

## 1. Общая архитектура

```mermaid
flowchart TB
    U[Пользователь] -->|claim + PDF + location| CHAT[pi/chat]

    CHAT --> CASE[Case Workspace\ncases/*.yaml + cases/*.md]
    CHAT --> PDF[sources/pdf/\nлокальные PDF]

    PDF --> EXTRACT[PDF Extraction\nsources/extracted/*.md + *.json]
    EXTRACT --> AGENT[Executor Agent\nпроверка факта]
    CASE --> AGENT

    AGENT --> MCP[MCP Research Layer]
    MCP --> PF[PapersFlow\ncitation graph / verify citation]
    MCP --> PS[paper-search-scihub\nsearch / DOI / PDF fallback]
    MCP --> WILEY[Wiley Scholar Gateway\nfull-text semantic search]

    AGENT --> GRAPH[Citation Chain\nMermaid graph]
    AGENT --> VERDICT[Verdict Engine\nconfirmed / distorted / unsupported / dead_end / ambiguous]

    GRAPH --> REPORT[outputs/*-report.md]
    VERDICT --> REPORT
    VERDICT --> YAML[outputs/*-result.yaml]

    REPORT --> REVIEW[Reviewer Agent]
    YAML --> REVIEW
    REVIEW --> FINAL[Final Case Status\nreviewer_verdict: agrees]

    FINAL --> WIKI[llm-wiki\nwiki/ + raw/ + meta/]
```

## 2. Pipeline одного кейса

```mermaid
sequenceDiagram
    participant User as Пользователь
    participant Pi as pi/chat
    participant Case as Case YAML/MD
    participant PDF as Local PDFs
    participant MCP as MCP tools
    participant Exec as Executor Agent
    participant Rev as Reviewer Agent
    participant Out as outputs/

    User->>Pi: claim + PDF + location
    Pi->>Case: init-case
    Pi->>PDF: copy PDF to sources/pdf/
    PDF->>Case: extract-pdf → extracted text
    Exec->>Case: найти точную цитату факта
    Exec->>MCP: resolve DOI / citation graph / download primary PDFs
    MCP-->>Exec: candidate sources + metadata + PDFs
    Exec->>PDF: read primary source PDFs
    Exec->>Case: add citation nodes + Mermaid graph
    Exec->>Out: render report + YAML result
    Rev->>Case: audit claim, citations, quotes, verdict
    Rev->>Out: reviewer_verdict
    Out-->>User: финальный отчёт
```

## 3. Состояния кейса

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> in_progress: выбран факт + PDF
    in_progress --> waiting_for_user_pdf: нужен недоступный источник
    waiting_for_user_pdf --> in_progress: пользователь загрузил PDF
    in_progress --> executor_done: исполнитель вынес предварительный verdict
    executor_done --> needs_revision: reviewer нашёл critical issues
    needs_revision --> in_progress: исправление цепочки / evidence
    executor_done --> final: reviewer_verdict = agrees
    final --> [*]
```

## 4. Структура файлов

```mermaid
flowchart LR
    ROOT[SHAD/] --> DOCS[docs/]
    ROOT --> CASES[cases/]
    ROOT --> SOURCES[sources/]
    ROOT --> OUTPUTS[outputs/]
    ROOT --> SCRIPTS[scripts/]
    ROOT --> WIKI[wiki/ raw/ meta/]

    DOCS --> PROTOCOL[protocol.md]
    DOCS --> ARCH[architecture.md]
    DOCS --> MVP[mvp-spec.md]
    DOCS --> REVIEWER[reviewer-workflow.md]
    DOCS --> VIS[architecture-visualization.md]

    CASES --> CASEYAML[case-id.yaml]
    CASES --> CASEMD[case-id.md\nMermaid graph]

    SOURCES --> PDFDIR[pdf/*.pdf]
    SOURCES --> EXTDIR[extracted/*.md + *.json]

    OUTPUTS --> REPORT[case-id-report.md]
    OUTPUTS --> RESULT[case-id-result.yaml]

    SCRIPTS --> FV[factverify.py]
```

## 5. Компоненты прототипа

```mermaid
flowchart TD
    CLI[scripts/factverify.py] --> INIT[init-case]
    CLI --> EX[extract-pdf]
    CLI --> ADD[add-node]
    CLI --> RENDER[render-report]

    INIT --> C1[cases/*.yaml]
    INIT --> C2[cases/*.md]
    EX --> E1[sources/extracted/*.md]
    EX --> E2[sources/extracted/*.json]
    ADD --> C1
    ADD --> C2
    RENDER --> O1[outputs/*-report.md]
    RENDER --> O2[outputs/*-result.yaml]
```

## 6. Verdict logic

```mermaid
flowchart TD
    A[Проверяемый факт] --> B{Есть точная цитата\nв исходной статье?}
    B -- no --> AMB[ambiguous]
    B -- yes --> C{Ссылка рядом с фактом\nрелевантна?}
    C -- no --> UNS[unsupported]
    C -- yes --> D{Источник доступен?}
    D -- no --> DEAD[citation_dead_end]
    D -- yes --> E{Источник подтверждает факт?}
    E -- no --> UNS
    E -- частично/с искажением --> DIST[distorted]
    E -- yes --> F{Найден первоисточник?}
    F -- yes --> CONF[confirmed\nprimary_source.found=true]
    F -- no --> CONF2[confirmed\nprimary_source.found=false]
```
