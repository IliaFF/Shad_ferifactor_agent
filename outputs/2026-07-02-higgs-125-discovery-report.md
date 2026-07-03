# Fact verification report: 2026-07-02-higgs-125-discovery

## Claim

```yaml
claim: "Бозон Хиггса был обнаружен в 2012 году, его масса около 125 GeV."
location: "Section 4 / Experimental constraints, SM-like Higgs Boson Discovery; extracted lines 346-349"
source_article: {"title": "Investigating the 95 GeV Higgs Boson Excesses within the I(1+2)HDM", "doi": null, "url": "https://arxiv.org/abs/2502.03631", "year": "2025", "pdf_path": "sources/pdf/2502.03631v2.pdf"}
```

## Verdict

```yaml
verdict:
  status: confirmed
  confidence: high
  summary: The claim is accurate if phrased as “about/approximately 125 GeV.” The source
    article cites the primary 2012 ATLAS and CMS discovery papers. ATLAS reports a neutral
    boson with measured mass 126.0 ± 0.4(stat) ± 0.4(sys) GeV and 5.9σ significance;
    CMS reports a new boson near 125 GeV with fitted mass 125.3 ± 0.4(stat) ± 0.5(syst)
    GeV and 5.0σ local significance.
primary_source:
  found: true
  is_primary_for_claim: true
  node_id: n1+n2
  citation: ATLAS Collaboration (2012), DOI 10.1016/j.physletb.2012.08.020, and CMS
    Collaboration (2012), DOI 10.1016/j.physletb.2012.08.021. These are the primary
    experimental discovery papers for the 2012 observation of the Higgs-like boson near
    125 GeV.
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

## Citation chain table

| Depth | Node | Source | Access | Quote | Assessment |
|---:|---|---|---|---|---|
| 0 | n0 | Investigating the 95 GeV Higgs Boson Excesses within the I(1+2)HDM | full_text | Source article has two relevant locations: Introduction: “Since the discovery of a Higgs boson at the LHC in July 2012 [1,2]...”; Section 4 / Experimental constraints: “the discovered SM-like Higgs boson with a mass of approximately 125 GeV” (this sentence cites HiggsSignals-3 [55] for the fitting code/measurements, not for the original discovery). | source article claim to verify |
| 1 | n1 | Observation of a new particle in the search for the Standard Model Higgs boson with the ATLAS detector at the LHC | full_text | ATLAS abstract: “Clear evidence for the production of a neutral boson with a measured mass of 126.0 ± 0.4 (stat) ± 0.4 (sys) GeV is presented. This observation ... has a significance of 5.9 standard deviations ... compatible with the production and decay of the Standard Model Higgs boson.” | Primary ATLAS 2012 discovery paper. Supports 2012 observation and mass approximately 125 GeV (ATLAS measured 126.0 GeV with uncertainties). |
| 1 | n2 | Observation of a new boson at a mass of 125 GeV with the CMS experiment at the LHC | full_text | CMS abstract: “An excess of events is observed ... with a local significance of 5.0 standard deviations, at a mass near 125 GeV, signalling the production of a new particle ... a fit to these signals gives a mass of 125.3 ± 0.4 (stat.) ± 0.5 (syst.) GeV.” | Primary CMS 2012 discovery paper. Directly supports mass near/about 125 GeV and observation of a new boson. |

## Reviewer result

```yaml
reviewer_agent_used: true
reviewer_verdict: agrees
confidence: high
critical_issues: []
minor_issues: []
missed_sources_or_links: []
verdict_assessment: The confirmed/high-confidence verdict is valid. The source article
  states discovery at the LHC in July 2012 with [1,2] and separately describes the
  discovered SM-like Higgs boson with mass approximately 125 GeV. ATLAS supports observation
  and mass 126.0 ± 0.4(stat) ± 0.4(sys) GeV; CMS supports observation near 125 GeV
  and mass 125.3 ± 0.4(stat.) ± 0.5(syst.) GeV. The approximate wording 'около 125
  GeV' correctly handles the values and uncertainties.
required_changes: []
```

## Remaining uncertainty

- No blocker for the approximate claim. If the claim were “exactly 125 GeV,” it would be distorted because ATLAS and CMS report measured values with uncertainties (126.0 and 125.3 GeV, respectively).
