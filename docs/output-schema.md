# Output schema

```yaml
case_id: string
claim_checked: string
source_article:
  title: string | null
  doi: string | null
  url: string | null
  location: string | null
verdict:
  status: confirmed | distorted | unsupported | citation_dead_end | ambiguous
  confidence: low | medium | high
  summary: string
primary_source:
  found: boolean
  is_primary_for_claim: boolean | null
  citation: string | null
  url_or_doi: string | null
citation_chain:
  - depth: integer
    source_title: string
    source_type: primary | review | meta_analysis | dataset | method | commentary | unknown
    url_or_doi: string | null
    access_status: full_text | abstract_only | inaccessible
    relevant_quote: string | null
    cited_next: string | null
    assessment: direct_support | partial_support | contradicts | no_support | unclear
comparison:
  number_match: true | false | null
  unit_match: true | false | null
  population_match: true | false | null
  context_match: true | false | null
  causality_preserved: true | false | null
  uncertainty_preserved: true | false | null
remaining_uncertainty:
  - string
review:
  reviewer_agent_used: boolean
  reviewer_verdict: agrees | disagrees | needs_revision | null
  reviewer_notes: string | null
audit_trail:
  checked_at: ISO-8601 string
  tools_or_databases_used:
    - string
```
