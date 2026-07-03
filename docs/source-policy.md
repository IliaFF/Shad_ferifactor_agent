# Source access and evidence policy

## Preferred retrieval order

1. Publisher full text / official PDF.
2. DOI landing page with full text.
3. PubMed Central / institutional repository.
4. Author accepted manuscript.
5. Preprint server, if the cited object is a preprint.
6. Abstract-only metadata as fallback, never enough for `verified_primary` unless the fact is explicitly in the abstract and the abstract is the cited source.

## Source type hierarchy

| Type | Can establish primary verification? | Notes |
|---|---:|---|
| Original empirical study | yes | if the fact is measured/calculated there |
| Dataset / registry / statistical report | yes | if the fact is directly reported there |
| Method paper | yes, for method claims | not for empirical claims unless it contains data |
| Meta-analysis | sometimes | primary for pooled estimate, secondary for included-study facts |
| Review article | no by default | use to find earlier sources |
| Commentary/editorial | no by default | useful for interpretation, weak for factual verification |
| Abstract-only record | rarely | mark uncertainty clearly |

## Access failures

If a source is inaccessible:

- record attempted URL/DOI;
- record whether abstract, references, or snippets were accessible;
- do not infer content from title alone;
- use `citation_dead_end` if the inaccessible source is necessary for the chain.

## Citation integrity rules

- Do not treat a citation as supporting a claim unless the cited source contains a matching fragment.
- Do not accept secondary citations as final if the task asks for первоисточник.
- Preserve negative findings: “source does not contain the claim” is a valid result.
