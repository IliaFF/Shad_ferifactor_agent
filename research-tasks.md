# Research Tasks: научная проверка фактов через цитирования

## Phase 0 — Project scaffolding

- [x] Создать структуру проекта.
- [x] Инициализировать wiki-хранилище источников и анализов.
- [x] Зафиксировать протокол проверки.
- [x] Создать шаблон кейса.
- [x] Провести архитектурный опрос и зафиксировать решения в `docs/architecture.md`.

## Phase 1 — Methodology and quality criteria

- [ ] Уточнить допустимые источники: DOI, PubMed, CrossRef, Semantic Scholar, издательские PDF, препринты.
  - DONE: список источников и приоритет доступа записан в `docs/source-policy.md`.
- [ ] Описать уровни доказательности для типов источников.
  - DONE: таблица уровней источников добавлена в протокол или отдельный документ.
- [x] Определить максимальную глубину citation-chain по умолчанию.
  - DONE: жёсткого лимита нет; идём до первоисточника, искажения, неподтверждения, неоднозначности или dead end.

## Phase 2 — Case workflow

- [ ] Реализовать процедуру создания кейса из входного факта.
  - DONE: для нового факта создаётся файл `cases/<case-id>.md` по шаблону.
- [x] Описать формат machine-readable результата.
  - DONE: JSON/YAML schema результата лежит в `docs/output-schema.md`.
- [ ] Добавить пример демонстрационного кейса.
  - DONE: в `examples/` есть один полностью заполненный пример.

## Phase 3 — Agent workflow

- [x] Описать пошаговый prompt/procedure для агента.
  - DONE: агентский workflow сохранён в `docs/agent-workflow.md`.
- [x] Определить правила остановки и эскалации неопределённости.
  - DONE: правила отражены в протоколе.
- [x] Определить политику цитирования фрагментов и ссылок.
  - DONE: отчёт требует точные цитаты и ссылки на источник.
- [x] Описать процедуру независимой проверки агентом-рецензентом.
  - DONE: reviewer checklist добавлен в `docs/reviewer-workflow.md`.
- [x] Зафиксировать технический MVP.
  - DONE: `docs/mvp-spec.md` описывает pipeline, Mermaid-граф, директории, YAML-модель и definition of done.

## Phase 3.5 — Technical MVP

- [x] Реализовать минимальный Python-прототип.
  - DONE: `scripts/factverify.py` с командами `init-case`, `extract-pdf`, `add-node`, `render-report`.
- [x] Подключить локальное хранение PDF и extraction artifacts.
  - DONE: `sources/pdf/` и `sources/extracted/`.
- [x] Создать реальный PDF-backed case.
  - DONE: `cases/2026-07-02-s41467-018-06966-9.yaml`.
- [ ] Заполнить первый реальный факт и пройти citation chain.
  - DONE: выбран claim, извлечена релевантная ссылка, добавлены узлы и verdict.

## Phase 4 — Validation

- [x] Найти и описать внешние benchmark'и для близких задач.
  - DONE: `docs/benchmark-landscape.md`.
- [x] Создать тестовый placeholder-кейс до выбора реального факта.
  - DONE: `cases/2026-07-02-test-placeholder.md` и `outputs/2026-07-02-test-placeholder-result.yaml`.
- [ ] Прогнать 2–3 тестовых факта разного типа.
  - DONE: есть отчёты по числовому, эмпирическому и обзорному утверждению.
- [ ] Сравнить вердикты с ручной проверкой.
  - DONE: известны ошибки агента и улучшения протокола.
