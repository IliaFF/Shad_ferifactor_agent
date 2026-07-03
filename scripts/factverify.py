#!/usr/bin/env python3
"""SHAD fact-verification prototype.

Minimal technical MVP for local PDF-backed citation-chain cases.

Commands:
  init-case     create cases/<case-id>.yaml and .md
  extract-pdf   extract text/page stats from a local PDF
  add-node      append/update a citation-chain node
  render-report render outputs/<case-id>-report.md and result.yaml

The script intentionally keeps the workflow agent-friendly: it does not try to
solve citation verification automatically. It creates auditable state files that
Pi/MCP tools and reviewer agents can update.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import shutil
import sys
from pathlib import Path
from textwrap import indent
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "cases"
OUTPUTS = ROOT / "outputs"
PDF_DIR = ROOT / "sources" / "pdf"
EXTRACTED = ROOT / "sources" / "extracted"

VERDICTS = {"confirmed", "distorted", "unsupported", "citation_dead_end", "ambiguous"}


def slugify(text: str, max_len: int = 60) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9а-яё]+", "-", text, flags=re.IGNORECASE)
    text = re.sub(r"-+", "-", text).strip("-")
    return (text[:max_len].strip("-") or "case").lower()


def today() -> str:
    return dt.date.today().isoformat()


def now_iso() -> str:
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()


def read_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        raise SystemExit(f"Missing file: {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8"))
    return data or {}


def write_yaml(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


def case_paths(case_id: str) -> tuple[Path, Path]:
    return CASES / f"{case_id}.yaml", CASES / f"{case_id}.md"


def copy_pdf_to_project(pdf: str | None) -> str | None:
    if not pdf:
        return None
    src = Path(pdf).expanduser()
    if not src.is_absolute():
        src = (ROOT / src).resolve()
    if not src.exists():
        raise SystemExit(f"PDF not found: {src}")
    PDF_DIR.mkdir(parents=True, exist_ok=True)
    dst = PDF_DIR / src.name
    if src.resolve() != dst.resolve():
        shutil.copy2(src, dst)
    return str(dst.relative_to(ROOT))


def make_case_markdown(case: dict[str, Any]) -> str:
    graph = mermaid_graph(case)
    yml = yaml.safe_dump(case, allow_unicode=True, sort_keys=False)
    return f"""# Case: {case['case_id']}

## Machine state

```yaml
{yml}```

## Citation graph

```mermaid
{graph}```

## Working notes

- Executor should fill `claim_quote`, citation candidates, citation nodes, and assessments.
- If a required PDF is unavailable, set status to `waiting_for_user_pdf` and ask user to place it in `sources/pdf/`.
- Reviewer must use `docs/reviewer-workflow.md` before finalization.
"""


def mermaid_graph(case: dict[str, Any]) -> str:
    nodes = case.get("citation_nodes") or []
    edges = case.get("citation_edges") or []
    if not nodes:
        return "flowchart LR\n    n0[\"❓ n0 no nodes yet\"]\n"

    def status_icon(node: dict[str, Any]) -> str:
        if node.get("is_primary_candidate") is True:
            return "✅"
        support = node.get("supports_claim")
        if support is True:
            return "🟡"
        if support is False:
            return "❌"
        if node.get("access_status") in {"inaccessible", "waiting_for_user"}:
            return "⛔"
        return "❓"

    lines = ["flowchart LR"]
    for node in nodes:
        nid = node.get("node_id", "n?")
        title = node.get("title") or "untitled"
        label = f"{status_icon(node)} {nid}: {title}"
        note = node.get("graph_note") or node.get("assessment") or ""
        if note:
            label += f"\\n{note}"
        label = label.replace('"', "'")
        lines.append(f"    {nid}[\"{label}\"]")
    for edge in edges:
        src = edge.get("from")
        dst = edge.get("to")
        rel = (edge.get("relation") or "cites").replace('"', "'")
        if src and dst:
            lines.append(f"    {src} -->|{rel}| {dst}")
    return "\n".join(lines) + "\n"


def command_init_case(args: argparse.Namespace) -> None:
    claim_slug = slugify(args.slug or args.claim or args.title or "case")
    case_id = args.case_id or f"{today()}-{claim_slug}"
    yaml_path, md_path = case_paths(case_id)
    if yaml_path.exists() and not args.force:
        raise SystemExit(f"Case already exists: {yaml_path} (use --force)")

    pdf_rel = copy_pdf_to_project(args.pdf)
    case: dict[str, Any] = {
        "case_id": case_id,
        "created_at": now_iso(),
        "updated_at": now_iso(),
        "status": "draft",
        "claim": args.claim,
        "expected_context": args.expected_context,
        "source_article": {
            "title": args.title,
            "doi": args.doi,
            "url": args.url,
            "year": args.year,
            "pdf_path": pdf_rel,
        },
        "location": args.location,
        "claim_decomposition": {
            "fact_type": args.fact_type,
            "atomic_claims": [args.claim] if args.claim else [],
            "variables_or_entities": [],
            "required_context": {},
        },
        "citation_candidates": [],
        "citation_nodes": [
            {
                "node_id": "n0",
                "depth": 0,
                "title": args.title or "source article",
                "doi": args.doi,
                "url": args.url,
                "pdf_path": pdf_rel,
                "source_type": "article",
                "access_status": "full_text" if pdf_rel else "waiting_for_user",
                "claim_quote": None,
                "reference_used": None,
                "supports_claim": "unclear",
                "is_primary_candidate": None,
                "assessment": "source article",
            }
        ],
        "citation_edges": [],
        "mcp_context": {
            "recommended_tools": [
                "papersflow_verify_citation",
                "papersflow_get_citation_graph",
                "papersflow_expand_citation_graph",
                "paper_search_scihub_get_crossref_paper_by_doi",
                "paper_search_scihub_download_with_fallback",
                "wiley_scholar_gateway_semanticSearch",
            ],
            "notes": [],
        },
        "verdict": {"status": None, "confidence": None, "summary": None},
        "primary_source": {"found": None, "is_primary_for_claim": None, "node_id": None, "citation": None},
        "review": {"reviewer_agent_used": False, "reviewer_verdict": None, "reviewer_notes": None},
    }
    write_yaml(yaml_path, case)
    md_path.write_text(make_case_markdown(case), encoding="utf-8")
    print(f"Created {yaml_path}")
    print(f"Created {md_path}")


def extract_pages(pdf_path: Path) -> list[dict[str, Any]]:
    try:
        import fitz  # PyMuPDF

        doc = fitz.open(pdf_path)
        pages = []
        for i, page in enumerate(doc, start=1):
            text = page.get_text("text") or ""
            pages.append({"page": i, "chars": len(text), "text": text})
        doc.close()
        return pages
    except Exception:
        try:
            from pypdf import PdfReader

            reader = PdfReader(str(pdf_path))
            pages = []
            for i, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                pages.append({"page": i, "chars": len(text), "text": text})
            return pages
        except Exception as exc:
            raise SystemExit(f"PDF extraction failed: {exc}") from exc


def command_extract_pdf(args: argparse.Namespace) -> None:
    pdf = Path(args.pdf)
    if not pdf.is_absolute():
        pdf = ROOT / pdf
    if not pdf.exists():
        raise SystemExit(f"PDF not found: {pdf}")
    pages = extract_pages(pdf)
    text = "\n\n".join(f"\n\n--- PAGE {p['page']} ({p['chars']} chars) ---\n\n{p['text']}" for p in pages)
    out = EXTRACTED / f"{pdf.stem}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(f"# Extracted text: {pdf.name}\n{text}\n", encoding="utf-8")
    stats = {
        "pdf": str(pdf.relative_to(ROOT) if pdf.is_relative_to(ROOT) else pdf),
        "pages": len(pages),
        "total_chars": sum(p["chars"] for p in pages),
        "empty_pages": [p["page"] for p in pages if p["chars"] < 20],
        "needs_ocr": sum(p["chars"] for p in pages) < 200,
        "extracted_path": str(out.relative_to(ROOT)),
    }
    stats_path = EXTRACTED / f"{pdf.stem}.json"
    stats_path.write_text(json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(stats, ensure_ascii=False, indent=2))


def command_add_node(args: argparse.Namespace) -> None:
    yaml_path, md_path = case_paths(args.case_id)
    case = read_yaml(yaml_path)
    nodes = case.setdefault("citation_nodes", [])
    node_id = args.node_id or f"n{len(nodes)}"
    existing = next((n for n in nodes if n.get("node_id") == node_id), None)
    payload = {
        "node_id": node_id,
        "depth": args.depth if args.depth is not None else len(nodes),
        "title": args.title,
        "doi": args.doi,
        "url": args.url,
        "pdf_path": args.pdf,
        "source_type": args.source_type,
        "access_status": args.access_status,
        "claim_quote": args.quote,
        "reference_used": args.reference_used,
        "supports_claim": args.supports_claim,
        "is_primary_candidate": args.primary,
        "assessment": args.assessment,
        "graph_note": args.graph_note,
    }
    payload = {k: v for k, v in payload.items() if v is not None}
    if existing:
        existing.update(payload)
    else:
        nodes.append(payload)
    if args.from_node:
        case.setdefault("citation_edges", []).append({"from": args.from_node, "to": node_id, "relation": args.relation})
    case["updated_at"] = now_iso()
    write_yaml(yaml_path, case)
    md_path.write_text(make_case_markdown(case), encoding="utf-8")
    print(f"Updated {yaml_path}")


def command_render_report(args: argparse.Namespace) -> None:
    yaml_path, md_path = case_paths(args.case_id)
    case = read_yaml(yaml_path)
    OUTPUTS.mkdir(parents=True, exist_ok=True)
    graph = mermaid_graph(case)
    nodes = case.get("citation_nodes") or []
    rows = []
    for n in nodes:
        rows.append(
            f"| {n.get('depth','')} | {n.get('node_id','')} | {n.get('title','')} | "
            f"{n.get('access_status','')} | {str(n.get('claim_quote') or '').replace('|','/')} | "
            f"{n.get('assessment') or n.get('supports_claim') or ''} |"
        )
    result = {
        "case_id": case.get("case_id"),
        "claim_checked": case.get("claim"),
        "source_article": case.get("source_article"),
        "location": case.get("location"),
        "verdict": case.get("verdict"),
        "primary_source": case.get("primary_source"),
        "citation_chain": nodes,
        "citation_edges": case.get("citation_edges") or [],
        "review": case.get("review"),
        "audit_trail": {"checked_at": now_iso(), "generated_by": "scripts/factverify.py render-report"},
    }
    result_path = OUTPUTS / f"{args.case_id}-result.yaml"
    write_yaml(result_path, result)
    report = f"""# Fact verification report: {args.case_id}

## Claim

```yaml
claim: {json.dumps(case.get('claim'), ensure_ascii=False)}
location: {json.dumps(case.get('location'), ensure_ascii=False)}
source_article: {json.dumps(case.get('source_article'), ensure_ascii=False)}
```

## Verdict

```yaml
verdict:
{indent(yaml.safe_dump(case.get('verdict'), allow_unicode=True, sort_keys=False), '  ').rstrip()}
primary_source:
{indent(yaml.safe_dump(case.get('primary_source'), allow_unicode=True, sort_keys=False), '  ').rstrip()}
```

## Citation graph

```mermaid
{graph}```

## Citation chain table

| Depth | Node | Source | Access | Quote | Assessment |
|---:|---|---|---|---|---|
{chr(10).join(rows)}

## Reviewer result

```yaml
{yaml.safe_dump(case.get('review'), allow_unicode=True, sort_keys=False)}```

## Remaining uncertainty

{chr(10).join('- ' + str(item) for item in (case.get('remaining_uncertainty') or ['None recorded.']))}
"""
    report_path = OUTPUTS / f"{args.case_id}-report.md"
    report_path.write_text(report, encoding="utf-8")
    print(f"Wrote {report_path}")
    print(f"Wrote {result_path}")


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="SHAD fact-verification technical MVP")
    sub = p.add_subparsers(dest="command", required=True)

    init = sub.add_parser("init-case", help="create case yaml+markdown")
    init.add_argument("--case-id")
    init.add_argument("--slug")
    init.add_argument("--claim", required=True)
    init.add_argument("--pdf")
    init.add_argument("--location", required=True)
    init.add_argument("--expected-context")
    init.add_argument("--title")
    init.add_argument("--doi")
    init.add_argument("--url")
    init.add_argument("--year")
    init.add_argument("--fact-type", default="other")
    init.add_argument("--force", action="store_true")
    init.set_defaults(func=command_init_case)

    ext = sub.add_parser("extract-pdf", help="extract text from PDF")
    ext.add_argument("pdf")
    ext.set_defaults(func=command_extract_pdf)

    add = sub.add_parser("add-node", help="append/update citation node")
    add.add_argument("case_id")
    add.add_argument("--node-id")
    add.add_argument("--from-node")
    add.add_argument("--relation", default="cites_as_support")
    add.add_argument("--depth", type=int)
    add.add_argument("--title", required=True)
    add.add_argument("--doi")
    add.add_argument("--url")
    add.add_argument("--pdf")
    add.add_argument("--source-type", default="unknown")
    add.add_argument("--access-status", default="unknown")
    add.add_argument("--quote")
    add.add_argument("--reference-used")
    add.add_argument("--supports-claim", choices=["true", "false", "partial", "unclear"], default="unclear")
    add.add_argument("--primary", action="store_true")
    add.add_argument("--assessment")
    add.add_argument("--graph-note")
    add.set_defaults(func=command_add_node)

    render = sub.add_parser("render-report", help="render markdown report + YAML result")
    render.add_argument("case_id")
    render.set_defaults(func=command_render_report)
    return p


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
