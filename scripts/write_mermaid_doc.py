#!/usr/bin/env python3
"""Write Mermaid-focused Markdown and optional renderable HTML into a docs directory."""

from __future__ import annotations

import argparse
import html
import re
from pathlib import Path


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9\u4e00-\u9fff]+", "-", value.strip()).strip("-")
    return slug.lower() or "mermaid-diagram"


def extract_mermaid_blocks(markdown: str) -> list[str]:
    pattern = re.compile(r"```mermaid\s*(.*?)```", re.DOTALL | re.IGNORECASE)
    return [match.strip() for match in pattern.findall(markdown)]


def strip_mermaid_blocks(markdown: str) -> str:
    pattern = re.compile(r"```mermaid\s*.*?```", re.DOTALL | re.IGNORECASE)
    return pattern.sub("", markdown).strip()


def build_html(title: str, body: str) -> str:
    diagrams = extract_mermaid_blocks(body)
    notes = strip_mermaid_blocks(body)
    diagram_html = "\n".join(
        f'<pre class="mermaid">\n{html.escape(diagram)}\n</pre>' for diagram in diagrams
    )
    notes_html = ""
    if notes:
        notes_html = f"<h2>Notes</h2>\n<pre>{html.escape(notes)}</pre>"

    if not diagrams:
        diagram_html = "<p>No Mermaid diagram block was found.</p>"

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <style>
    body {{
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      line-height: 1.5;
      margin: 32px auto;
      max-width: 1100px;
      padding: 0 20px;
      color: #202124;
    }}
    h1 {{ font-size: 28px; }}
    .diagram {{
      border: 1px solid #d0d7de;
      border-radius: 8px;
      padding: 20px;
      overflow-x: auto;
      background: #fff;
    }}
    pre {{ white-space: pre-wrap; }}
  </style>
</head>
<body>
  <h1>{html.escape(title)}</h1>
  <div class="diagram">
{diagram_html}
  </div>
{notes_html}
  <script type="module">
    import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs";
    mermaid.initialize({{ startOnLoad: true, securityLevel: "strict" }});
  </script>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Create docs/<slug>.md and/or docs/<slug>.html from Mermaid Markdown content."
    )
    parser.add_argument("--title", required=True, help="Document title.")
    parser.add_argument("--slug", help="Output filename without .md.")
    body_group = parser.add_mutually_exclusive_group(required=True)
    body_group.add_argument(
        "--body",
        help="Path to a Markdown file containing the Mermaid block and notes.",
    )
    body_group.add_argument(
        "--body-text",
        help="Markdown text containing the Mermaid block and notes.",
    )
    parser.add_argument(
        "--repo",
        default=".",
        help="Repository or project root. Defaults to the current working directory.",
    )
    parser.add_argument(
        "--output-dir",
        default="docs",
        help="Output directory relative to --repo. Defaults to docs.",
    )
    parser.add_argument(
        "--format",
        choices=("md", "html", "both"),
        default="md",
        help="Output format. Use html or both when the console cannot render Mermaid.",
    )
    args = parser.parse_args()

    repo = Path(args.repo).resolve()
    docs_dir = repo / args.output_dir
    docs_dir.mkdir(parents=True, exist_ok=True)

    if args.body:
        body = Path(args.body).resolve().read_text(encoding="utf-8").strip()
    else:
        body = args.body_text.strip()

    slug = slugify(args.slug or args.title)
    content = f"# {args.title}\n\n{body}\n"
    written: list[Path] = []

    if args.format in ("md", "both"):
        md_path = docs_dir / f"{slug}.md"
        md_path.write_text(content, encoding="utf-8")
        written.append(md_path)

    if args.format in ("html", "both"):
        html_path = docs_dir / f"{slug}.html"
        html_path.write_text(build_html(args.title, body), encoding="utf-8")
        written.append(html_path)

    for path in written:
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
