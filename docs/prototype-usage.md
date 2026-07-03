# Prototype usage

## Что реализовано

Технический MVP живёт в `scripts/factverify.py`. Это минимальный Python-инструмент, который создаёт и обновляет аудируемые кейсы проверки фактов.

Он не заменяет агента: агент по-прежнему читает PDF, вызывает MCP, принимает решения и запускает рецензента. Скрипт отвечает за структуру, файлы, Mermaid-граф и YAML/Markdown-артефакты.

## Команды

### 1. Создать case

```bash
./scripts/factverify.py init-case \
  --case-id 2026-07-02-s41467-018-06966-9 \
  --claim "..." \
  --pdf sources/pdf/2018-nature-communications-s41467-018-06966-9.pdf \
  --location "page/section/paragraph" \
  --title "Stability and nature of the volume collapse of ε-Fe2O3 under extreme conditions" \
  --doi "10.1038/s41467-018-06966-9" \
  --url "https://doi.org/10.1038/s41467-018-06966-9" \
  --year 2018
```

Создаёт:

```text
cases/<case-id>.yaml
cases/<case-id>.md
```

### 2. Извлечь текст из PDF

```bash
./scripts/factverify.py extract-pdf sources/pdf/2018-nature-communications-s41467-018-06966-9.pdf
```

Создаёт:

```text
sources/extracted/2018-nature-communications-s41467-018-06966-9.md
sources/extracted/2018-nature-communications-s41467-018-06966-9.json
```

Если текст почти пустой, `needs_ocr: true`.

### 3. Добавить узел citation chain

```bash
./scripts/factverify.py add-node <case-id> \
  --node-id n1 \
  --from-node n0 \
  --title "Cited paper title" \
  --doi "..." \
  --source-type article \
  --access-status full_text \
  --supports-claim unclear \
  --assessment "why this node matters"
```

Команда обновляет YAML, Markdown и Mermaid-граф.

### 4. Сгенерировать отчёт

```bash
./scripts/factverify.py render-report <case-id>
```

Создаёт:

```text
outputs/<case-id>-report.md
outputs/<case-id>-result.yaml
```

## MCP-интеграция в ручном прототипе

Для каждого кейса агент должен использовать MCP как внешние исследовательские инструменты:

- `paper_search_scihub_get_crossref_paper_by_doi` — нормализация DOI/metadata;
- `papersflow_get_citation_graph` — стартовый граф цитирования;
- `papersflow_expand_citation_graph` — расширение цепочки;
- `papersflow_verify_citation` — проверка citation string;
- `paper_search_scihub_download_with_fallback` — поиск PDF через доступные источники;
- `paper_search_scihub_search_unpaywall` — поиск open access версии;
- `wiley_scholar_gateway_semanticSearch` — полнотекстовый академический поиск для фоновой проверки.

Важно: MCP-результаты — это подсказки для поиска, а не финальное доказательство. Финальное доказательство должно ссылаться на точный фрагмент текста из PDF/источника.

## Текущий тестовый PDF

PDF уже лежит здесь:

```text
sources/pdf/2018-nature-communications-s41467-018-06966-9.pdf
```

Текст извлечён сюда:

```text
sources/extracted/2018-nature-communications-s41467-018-06966-9.md
```

Создан case:

```text
cases/2026-07-02-s41467-018-06966-9.yaml
cases/2026-07-02-s41467-018-06966-9.md
```

Создан отчёт:

```text
outputs/2026-07-02-s41467-018-06966-9-report.md
outputs/2026-07-02-s41467-018-06966-9-result.yaml
```

## Следующее действие

Нужно выбрать конкретный факт из PDF, например из abstract/results:

> “ε-Fe2O3 is stable at pressures up to 27 GPa. Above 27 GPa, a volume collapse has been observed...”

После выбора факта агент заполнит `claim_quote`, определит ссылку рядом с фактом и начнёт проход по citation chain.
