# Case: 2026-07-02-higgs-125-discovery

## Machine state

```yaml
case_id: 2026-07-02-higgs-125-discovery
created_at: '2026-07-02T17:40:09+00:00'
updated_at: '2026-07-02T21:10:00+00:00'
status: final
claim: Бозон Хиггса был обнаружен в 2012 году, его масса около 125 GeV.
expected_context: Проверить, ведут ли ссылки к первичным статьям ATLAS/CMS 2012 и
  корректно ли передано значение массы около 125 GeV.
source_article:
  title: Investigating the 95 GeV Higgs Boson Excesses within the I(1+2)HDM
  doi: null
  url: https://arxiv.org/abs/2502.03631
  year: '2025'
  pdf_path: sources/pdf/2502.03631v2.pdf
location: Section 4 / Experimental constraints, SM-like Higgs Boson Discovery; extracted
  lines 346-349
claim_decomposition:
  fact_type: particle-physics experimental discovery / mass measurement
  atomic_claims:
  - The Higgs boson / SM-like Higgs boson was discovered/observed in 2012.
  - The observed boson mass is approximately 125 GeV.
  variables_or_entities:
  - Higgs boson
  - ATLAS
  - CMS
  - LHC
  - mass near 125 GeV
  required_context:
    field: particle physics
    experiments: ATLAS and CMS at the LHC
    year: '2012'
    quantity: mass in GeV
citation_candidates:
- ref_id: '1'
  citation: ATLAS collaboration, Observation of a new particle in the search for the
    Standard Model Higgs boson with the ATLAS detector at the LHC, Phys. Lett. B 716
    (2012) 1 [1207.7214]. DOI 10.1016/j.physletb.2012.08.020
  why_relevant: Primary ATLAS observation paper cited in the source article references.
  source_type: primary_experimental
  access: 'full_text; PDF: sources/pdf/1207.7214.pdf'
- ref_id: '2'
  citation: CMS collaboration, Observation of a New Boson at a Mass of 125 GeV with
    the CMS Experiment at the LHC, Phys. Lett. B 716 (2012) 30 [1207.7235]. DOI 10.1016/j.physletb.2012.08.021
  why_relevant: Primary CMS observation paper cited in the source article references.
  source_type: primary_experimental
  access: 'full_text; PDF: sources/pdf/1207.7235.pdf'
citation_nodes:
- node_id: n0
  depth: 0
  title: Investigating the 95 GeV Higgs Boson Excesses within the I(1+2)HDM
  doi: null
  url: https://arxiv.org/abs/2502.03631
  pdf_path: sources/pdf/2502.03631v2.pdf
  source_type: article
  access_status: full_text
  claim_quote: 'Source article has two relevant locations: Introduction: “Since the
    discovery of a Higgs boson at the LHC in July 2012 [1,2]...”; Section 4 / Experimental
    constraints: “the discovered SM-like Higgs boson with a mass of approximately
    125 GeV” (this sentence cites HiggsSignals-3 [55] for the fitting code/measurements,
    not for the original discovery).'
  reference_used: References [1] ATLAS 2012 and [2] CMS 2012 support the July 2012
    discovery statement in the Introduction; [55] is adjacent to the Section 4 measurement-compatibility
    code statement and is not followed for primary discovery provenance.
  supports_claim: unclear
  is_primary_candidate: null
  assessment: source article claim to verify
- node_id: n1
  depth: 1
  title: Observation of a new particle in the search for the Standard Model Higgs
    boson with the ATLAS detector at the LHC
  doi: 10.1016/j.physletb.2012.08.020
  url: https://doi.org/10.1016/j.physletb.2012.08.020
  arxiv: '1207.7214'
  pdf_path: sources/pdf/1207.7214.pdf
  source_type: primary_experimental_article
  access_status: full_text
  claim_quote: 'ATLAS abstract: “Clear evidence for the production of a neutral boson
    with a measured mass of 126.0 ± 0.4 (stat) ± 0.4 (sys) GeV is presented. This
    observation ... has a significance of 5.9 standard deviations ... compatible with
    the production and decay of the Standard Model Higgs boson.”'
  reference_used: null
  supports_claim: true
  is_primary_candidate: true
  assessment: Primary ATLAS 2012 discovery paper. Supports 2012 observation and mass
    approximately 125 GeV (ATLAS measured 126.0 GeV with uncertainties).
  graph_note: primary ATLAS; 126.0±0.6 GeV
- node_id: n2
  depth: 1
  title: Observation of a new boson at a mass of 125 GeV with the CMS experiment at
    the LHC
  doi: 10.1016/j.physletb.2012.08.021
  url: https://doi.org/10.1016/j.physletb.2012.08.021
  arxiv: '1207.7235'
  pdf_path: sources/pdf/1207.7235.pdf
  source_type: primary_experimental_article
  access_status: full_text
  claim_quote: 'CMS abstract: “An excess of events is observed ... with a local significance
    of 5.0 standard deviations, at a mass near 125 GeV, signalling the production
    of a new particle ... a fit to these signals gives a mass of 125.3 ± 0.4 (stat.)
    ± 0.5 (syst.) GeV.”'
  reference_used: null
  supports_claim: true
  is_primary_candidate: true
  assessment: Primary CMS 2012 discovery paper. Directly supports mass near/about
    125 GeV and observation of a new boson.
  graph_note: primary CMS; 125.3±0.6 GeV
citation_edges:
- from: n0
  to: n1
  relation: ref1 primary observation
- from: n0
  to: n2
  relation: ref2 primary observation
mcp_context:
  recommended_tools:
  - papersflow_verify_citation
  - papersflow_get_citation_graph
  - papersflow_expand_citation_graph
  - paper_search_scihub_get_crossref_paper_by_doi
  - paper_search_scihub_download_with_fallback
  - wiley_scholar_gateway_semanticSearch
  notes:
  - Copied and extracted user PDF 2502.03631v2.pdf.
  - Downloaded/extracted primary ATLAS arXiv 1207.7214 and CMS arXiv 1207.7235 using
    MCP paper-search-scihub.
  - papersflow_verify_citation resolved Physics Letters B DOIs for ATLAS and CMS.
verdict:
  status: confirmed
  confidence: high
  summary: The claim is accurate if phrased as “about/approximately 125 GeV.” The
    source article cites the primary 2012 ATLAS and CMS discovery papers. ATLAS reports
    a neutral boson with measured mass 126.0 ± 0.4(stat) ± 0.4(sys) GeV and 5.9σ significance;
    CMS reports a new boson near 125 GeV with fitted mass 125.3 ± 0.4(stat) ± 0.5(syst)
    GeV and 5.0σ local significance.
primary_source:
  found: true
  is_primary_for_claim: true
  node_id: n1+n2
  citation: ATLAS Collaboration (2012), DOI 10.1016/j.physletb.2012.08.020, and CMS
    Collaboration (2012), DOI 10.1016/j.physletb.2012.08.021. These are the primary
    experimental discovery papers for the 2012 observation of the Higgs-like boson
    near 125 GeV.
review:
  reviewer_agent_used: true
  reviewer_verdict: agrees
  confidence: high
  critical_issues: []
  minor_issues: []
  missed_sources_or_links: []
  verdict_assessment: The confirmed/high-confidence verdict is valid. The source article
    states discovery at the LHC in July 2012 with [1,2] and separately describes the
    discovered SM-like Higgs boson with mass approximately 125 GeV. ATLAS supports
    observation and mass 126.0 ± 0.4(stat) ± 0.4(sys) GeV; CMS supports observation
    near 125 GeV and mass 125.3 ± 0.4(stat.) ± 0.5(syst.) GeV. The approximate wording
    'около 125 GeV' correctly handles the values and uncertainties.
  required_changes: []
remaining_uncertainty:
- No blocker for the approximate claim. If the claim were “exactly 125 GeV,” it would
  be distorted because ATLAS and CMS report measured values with uncertainties (126.0
  and 125.3 GeV, respectively).
```

## Citation graph

```mermaid
flowchart LR
    n0["❓ n0: Investigating the 95 GeV Higgs Boson Excesses within the I(1+2)HDM\nsource article claim to verify"]
    n1["✅ n1: Observation of a new particle in the search for the Standard Model Higgs boson with the ATLAS detector at the LHC\nprimary ATLAS; 126.0±0.6 GeV"]
    n2["✅ n2: Observation of a new boson at a mass of 125 GeV with the CMS experiment at the LHC\nprimary CMS; 125.3±0.6 GeV"]
    n0 -->|ref1 primary observation| n1
    n0 -->|ref2 primary observation| n2
```

## Working notes

- Executor should fill `claim_quote`, citation candidates, citation nodes, and assessments.
- If a required PDF is unavailable, set status to `waiting_for_user_pdf` and ask user to place it in `sources/pdf/`.
- Reviewer must use `docs/reviewer-workflow.md` before finalization.
