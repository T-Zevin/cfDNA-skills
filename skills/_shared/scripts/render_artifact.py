#!/usr/bin/env python3
"""Render a cfDNA Skills passport or certificate JSON document as standalone HTML."""

from __future__ import annotations

import argparse
import html
import json
import sys
from pathlib import Path
from typing import Any


LABELS = {
    "research_passport": "RESEARCH PASSPORT",
    "reproducibility_passport": "REPRODUCIBILITY PASSPORT",
    "readiness_certificate": "DATA READINESS CERTIFICATE",
}


def esc(value: Any) -> str:
    return html.escape("" if value is None else str(value))


def render_badges(badges: list[dict[str, Any]]) -> str:
    output = []
    for badge in badges:
        tone = badge.get("tone", "neutral")
        if tone not in {"positive", "warning", "negative", "neutral", "info"}:
            tone = "neutral"
        output.append(
            f'<div class="badge {tone}"><span>{esc(badge.get("label"))}</span>'
            f'<strong>{esc(badge.get("value"))}</strong></div>'
        )
    return "".join(output)


def render_rows(rows: list[dict[str, Any]]) -> str:
    if not rows:
        return ""
    columns: list[str] = []
    for row in rows:
        for key in row:
            if key not in columns:
                columns.append(key)
    head = "".join(f"<th>{esc(column.replace('_', ' ').title())}</th>" for column in columns)
    body = []
    for row in rows:
        cells = []
        for column in columns:
            value = row.get(column, "")
            if isinstance(value, list):
                value = ", ".join(str(item) for item in value)
            elif isinstance(value, dict):
                value = json.dumps(value, ensure_ascii=False)
            cells.append(f"<td>{esc(value)}</td>")
        body.append("<tr>" + "".join(cells) + "</tr>")
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


def render_sections(sections: list[dict[str, Any]]) -> str:
    output = []
    for number, section in enumerate(sections, 1):
        text = section.get("text")
        paragraph = f"<p>{esc(text)}</p>" if text else ""
        rows = section.get("rows", [])
        if not isinstance(rows, list):
            rows = []
        output.append(
            '<section class="card">'
            f'<div class="section-number">{number:02d}</div>'
            f'<h2>{esc(section.get("heading", f"Section {number}"))}</h2>'
            f"{paragraph}{render_rows(rows)}</section>"
        )
    return "".join(output)


def validate_document(document: Any) -> dict[str, Any]:
    if not isinstance(document, dict):
        raise ValueError("input root must be an object")
    artifact_type = document.get("artifact_type")
    if artifact_type not in LABELS:
        raise ValueError(f"artifact_type must be one of {', '.join(LABELS)}")
    if not document.get("title"):
        raise ValueError("title is required")
    if not isinstance(document.get("sections", []), list):
        raise ValueError("sections must be a list")
    return document


def render(document: dict[str, Any]) -> str:
    artifact_type = document["artifact_type"]
    label = LABELS[artifact_type]
    title = esc(document["title"])
    subtitle = esc(document.get("subtitle", "Evidence-grounded decision artifact"))
    decision = esc(document.get("decision", "Review required"))
    summary = esc(document.get("summary", ""))
    badges = document.get("badges", [])
    sections = document.get("sections", [])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · cfDNA Skills</title>
<style>
:root {{ --ink:#102a2d; --muted:#607376; --paper:#f4f8f7; --card:#ffffff; --line:#d7e3e1; --teal:#006c67; --blue:#2357a6; --mint:#d9f0eb; --amber:#a65d00; --red:#a33b36; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; color:var(--ink); background:linear-gradient(145deg,#e6f4f0 0,#f8faf9 45%,#edf2f8 100%); font:15px/1.6 Inter,ui-sans-serif,system-ui,-apple-system,"Segoe UI",sans-serif; }}
.page {{ max-width:1120px; margin:0 auto; padding:52px 24px 80px; }}
.masthead {{ border-radius:26px; padding:38px; color:white; background:linear-gradient(122deg,#073f43,#006c67 58%,#2357a6); box-shadow:0 24px 70px rgba(16,42,45,.18); }}
.brand {{ font-size:13px; font-weight:800; letter-spacing:.16em; opacity:.78; }}
h1 {{ max-width:820px; margin:16px 0 4px; font-size:clamp(32px,6vw,62px); line-height:1.02; letter-spacing:-.04em; }}
.subtitle {{ margin:0; color:#d5efeb; font-size:18px; }}
.decision {{ display:inline-flex; margin-top:26px; padding:10px 16px; border:1px solid rgba(255,255,255,.38); border-radius:999px; background:rgba(255,255,255,.12); font-weight:800; }}
.summary {{ margin:28px 0 0; max-width:850px; font-size:17px; }}
.badges {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(155px,1fr)); gap:12px; margin:20px 0; }}
.badge {{ min-height:86px; padding:15px 17px; border:1px solid var(--line); border-radius:16px; background:rgba(255,255,255,.8); }}
.badge span {{ display:block; color:var(--muted); font-size:12px; font-weight:800; letter-spacing:.08em; text-transform:uppercase; }}
.badge strong {{ display:block; margin-top:6px; font-size:18px; }}
.badge.positive {{ border-color:#91cbbd; background:#edf9f5; }} .badge.warning {{ border-color:#e3bd80; background:#fff8eb; }}
.badge.negative {{ border-color:#dfa39f; background:#fff2f1; }} .badge.info {{ border-color:#9db8df; background:#f1f6fd; }}
.card {{ position:relative; margin-top:16px; padding:25px 26px; border:1px solid var(--line); border-radius:19px; background:var(--card); box-shadow:0 8px 30px rgba(16,42,45,.05); overflow:hidden; }}
.section-number {{ position:absolute; right:20px; top:9px; color:#e7eeee; font-size:42px; font-weight:900; letter-spacing:-.06em; }}
h2 {{ position:relative; margin:0 0 8px; padding-right:56px; font-size:21px; }} p {{ margin:8px 0; color:#304c4e; }}
.table-wrap {{ overflow:auto; margin-top:14px; }} table {{ width:100%; border-collapse:collapse; font-size:14px; }}
th,td {{ padding:11px 12px; border-bottom:1px solid var(--line); text-align:left; vertical-align:top; }} th {{ color:var(--teal); background:#f2f7f6; font-size:12px; letter-spacing:.03em; }}
footer {{ margin-top:24px; color:var(--muted); font-size:13px; text-align:center; }}
@media print {{ body {{ background:white; }} .page {{ padding:0; }} .masthead,.card,.badge {{ box-shadow:none; break-inside:avoid; }} }}
</style>
</head>
<body><main class="page">
<header class="masthead"><div class="brand">cfDNA SKILLS · {label}</div><h1>{title}</h1><p class="subtitle">{subtitle}</p><div class="decision">{decision}</div><p class="summary">{summary}</p></header>
<div class="badges">{render_badges(badges if isinstance(badges, list) else [])}</div>
{render_sections(sections)}
<footer>Generated from a structured cfDNA Skills artifact · verify source evidence before scientific use</footer>
</main></body></html>"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="artifact JSON file")
    parser.add_argument("output", type=Path, help="standalone HTML destination")
    args = parser.parse_args()
    try:
        document = validate_document(json.loads(args.input.read_text(encoding="utf-8")))
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(render(document), encoding="utf-8")
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2
    print(f"Rendered {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
