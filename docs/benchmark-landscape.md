# Benchmark landscape для citation-chain fact verification

## Вывод

Прямого общепринятого benchmark именно для нашей задачи — «дан факт из PDF, пройти по ссылкам до первоисточника и выявить искажение» — пока не видно. Есть близкие benchmark-семейства, которые покрывают отдельные подзадачи:

1. scientific claim verification;
2. biomedical/health evidence-based fact checking;
3. citation-context / citation-support verification;
4. citation intent / citation worthiness;
5. general fact verification over text/tables.

Для нашего прототипа лучше использовать их как компоненты, а затем собрать собственный mini-benchmark из кейсов с citation-chain audit.

## Кандидаты benchmark'ов

| Benchmark / dataset | Что проверяет | Размер / labels | Evidence | Насколько подходит нам |
|---|---|---|---|---|
| **SciFact** | Проверка научных утверждений по научным abstracts | 1,409 claims; SUPPORT / CONTRADICT / NOT ENOUGH INFO в SciFact-стиле | Abstracts научных статей; rationale sentences | Очень полезен для claim verification, но не проверяет проход по цепочке ссылок до первоисточника |
| **SCitance** | Scientific claim verification с использованием citation text | Claims связаны с cited documents; SUPPORT / CONTRADICT | Citation sentence + cited abstracts/documents | Ближе к нашей задаче, потому что claim возникает из citation context, но цепочка обычно одношаговая |
| **SemanticCite Dataset** | Проверка, поддерживает ли cited reference утверждение из citation text | 1,111 citation-reference pairs; SUPPORTED / PARTIALLY_SUPPORTED / UNSUPPORTED / UNCERTAIN | Citation claim + snippets из reference document + metadata | Очень релевантен: есть numerical citations, citation types, reasoning. Но источник выглядит как HF/arXiv-style dataset, нужно дополнительно проверить качество и воспроизводимость |
| **HEALTHVER** | Health-related claim verification against scientific evidence | 14,330 evidence-claim pairs; SUPPORT / REFUTE / NEUTRAL | Scientific articles, COVID/health claims | Хорош для медицинских утверждений и real-world claims, но не про citation-chain provenance |
| **FEVEROUS** | Fact verification по Wikipedia text + tables/lists | 87,026 claims; SUPPORTED / REFUTED / NOT ENOUGH INFO | Wikipedia text + structured evidence | Полезен для table/text evidence retrieval и evaluation protocol, но не научные статьи и не цитирования |
| **SciCite** | Citation intent classification | Labels типа background / method / result comparison | Citation contexts | Нужен как вспомогательная задача: понять, ссылка доказывает факт или просто background |
| **CiteWorth** | Citation-worthiness detection | Sentence/paragraph context; нужно ли утверждению citation | Scientific document text | Вспомогательно: помогает определить, какие предложения требуют проверки источника |
| **CiteAudit** | Проверка научных references в эпоху LLM | Benchmark для citation/reference verification | Citation existence + metadata / reference consistency | Потенциально полезен для проверки «существует ли ссылка и совпадает ли metadata», но не заменяет проверку факта |

## Что покрывает каждый benchmark в нашем pipeline

```mermaid
flowchart LR
    A[Claim + PDF + location] --> B[Citation-worthiness]
    B --> C[Citation intent / relevance]
    C --> D[Reference resolution]
    D --> E[Claim-evidence verification]
    E --> F[Citation-chain traversal]
    F --> G[Primary-source verdict]

    CW[CiteWorth] -.-> B
    SC[SciCite] -.-> C
    CA[CiteAudit] -.-> D
    SF[SciFact] -.-> E
    HV[HEALTHVER] -.-> E
    ST[SCitance] -.-> C
    ST -.-> E
    SM[SemanticCite] -.-> C
    SM -.-> E
    FV[FEVEROUS] -.-> E
```

## Главный gap

Существующие benchmark'и в основном проверяют одно из двух:

- claim → evidence → label;
- citation context → cited reference → support label.

Но наша задача требует большего:

```text
claim in citing paper
→ local citation near claim
→ cited source
→ claim-equivalent passage in cited source
→ if cited source is secondary, follow its citation
→ repeat until primary source / distortion / unsupported / dead end
```

То есть нам нужен benchmark не только на entailment, а на **citation-chain provenance**.

## Рекомендованная стратегия для проекта

### 1. Использовать внешние benchmark'и как proxy-tests

- **SciFact** — проверить качество claim-evidence verification.
- **SCitance / SemanticCite** — проверить citation support verification.
- **SciCite** — проверить citation intent/relevance.
- **CiteAudit** — проверить reference metadata consistency.

### 2. Создать собственный mini-benchmark

Минимальный набор для MVP:

| Тип кейса | Количество | Цель |
|---|---:|---|
| Подтверждённый факт с первоисточником | 3 | проверить `confirmed + primary_source.found=true` |
| Подтверждённый факт только через обзор | 2 | проверить `confirmed + primary_source.found=false` или продолжение цепочки |
| Искажённая цифра | 2 | проверить `distorted` |
| Scope/causality drift | 2 | проверить смысловое искажение |
| Неподтверждённая ссылка | 2 | проверить `unsupported` |
| Недоступная статья | 1–2 | проверить `citation_dead_end` и запрос PDF у пользователя |
| Неоднозначный случай | 1–2 | проверить `ambiguous` |

Итого: 13–15 кейсов для первой оценки.

### 3. Метрики для нашего benchmark'а

#### Verdict accuracy

Совпадает ли финальный статус агента с gold-label:

```text
confirmed / distorted / unsupported / citation_dead_end / ambiguous
```

#### Primary-source accuracy

Правильно ли агент определил:

```yaml
primary_source.found
primary_source.is_primary_for_claim
```

#### Chain completeness

Дошёл ли агент до правильного конечного узла цепочки.

#### Evidence quote accuracy

Выбрал ли агент правильный фрагмент текста в источнике.

#### Citation relevance accuracy

Правильно ли определил, какая ссылка относится к утверждению.

#### Distortion type detection

Для внутренних целей можно хранить тип drift, даже если финальный verdict простой:

```yaml
distortion_type: number_drift | scope_drift | causality_drift | uncertainty_drift | context_drift | none | unknown
```

## Источники

- SciFact: https://github.com/allenai/scifact; Wadden et al., “Fact or Fiction: Verifying Scientific Claims”, arXiv:2004.14974.
- HEALTHVER: Sarrouti et al. 2021, “Evidence-based Fact-Checking of Health-related Claims”, Findings EMNLP 2021, DOI: 10.18653/v1/2021.findings-emnlp.297.
- SCitance: https://github.com/larchlab/scitance; Alvarez & Bennett 2024, “Zero-shot Scientific Claim Verification Using LLMs and Citation Text”.
- SemanticCite Dataset: https://huggingface.co/datasets/sebsigma/SemanticCite-Dataset.
- SciCite: https://huggingface.co/datasets/allenai/scicite.
- FEVEROUS: Aly et al. 2021, FEVEROUS Shared Task, https://aclanthology.org/2021.fever-1.1/.
- CiteWorth: “CiteWorth: Cite-Worthiness Detection for Improved Scientific Document Understanding”, arXiv:2105.10912.
- CiteAudit: “You Cited It, But Did You Read It? A Benchmark for Verifying Scientific References in the LLM Era”, arXiv:2602.23452.
