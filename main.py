#!/usr/bin/env python3
"""Build a small static website from Markdown files using only Python's standard library."""
from __future__ import annotations
import argparse
import html
import re
from pathlib import Path

INLINE_CODE = re.compile(r"`([^`]+)`")
LINK = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")

def render_markdown(source: str) -> str:
    """Render a deliberately small, safe Markdown subset."""
    out, paragraph, in_list, in_code = [], [], False, False
    code_lines = []
    def flush_paragraph():
        if paragraph:
            text = " ".join(paragraph)
            text = html.escape(text)
            text = INLINE_CODE.sub(r"<code>\1</code>", text)
            text = LINK.sub(lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>' if m.group(2).startswith(("https://","http://","/","#","mailto:")) else m.group(1), text)
            out.append(f"<p>{text}</p>")
            paragraph.clear()
    for line in source.splitlines():
        if line.startswith("```"):
            if in_code:
                out.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
                code_lines, in_code = [], False
            else:
                flush_paragraph()
                if in_list:
                    out.append("</ul>"); in_list = False
                in_code = True
            continue
        if in_code:
            code_lines.append(line); continue
        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        item = re.match(r"^\s*[-*]\s+(.+)$", line)
        if heading:
            flush_paragraph()
            if in_list:
                out.append("</ul>"); in_list = False
            level = len(heading.group(1))
            out.append(f"<h{level}>{html.escape(heading.group(2))}</h{level}>")
        elif item:
            flush_paragraph()
            if not in_list:
                out.append("<ul>"); in_list = True
            out.append(f"<li>{html.escape(item.group(1))}</li>")
        elif not line.strip():
            flush_paragraph()
            if in_list:
                out.append("</ul>"); in_list = False
        else:
            paragraph.append(line.strip())
    flush_paragraph()
    if in_list: out.append("</ul>")
    if in_code:
        out.append("<pre><code>" + html.escape("\n".join(code_lines)) + "</code></pre>")
    return "\n".join(out)

def build(source_dir: Path, output_dir: Path, title: str = "My Site") -> int:
    if not source_dir.is_dir():
        raise ValueError(f"Source directory does not exist: {source_dir}")
    pages = sorted(source_dir.rglob("*.md"))
    output_dir.mkdir(parents=True, exist_ok=True)
    links = []
    for page in pages:
        relative = page.relative_to(source_dir).with_suffix(".html")
        target = output_dir / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        body = render_markdown(page.read_text(encoding="utf-8"))
        page_title = page.stem.replace("-", " ").replace("_", " ").title()
        document = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(page_title)} · {html.escape(title)}</title><link rel="stylesheet" href="{('../' * len(relative.parts[:-1]))}style.css"></head>
<body><main><nav><a href="{('../' * len(relative.parts[:-1]))}index.html">{html.escape(title)}</a></nav><article>{body}</article></main></body></html>"""
        target.write_text(document, encoding="utf-8")
        links.append((relative.as_posix(), page_title))
    items = "\n".join(f'<li><a href="{html.escape(url, quote=True)}">{html.escape(label)}</a></li>' for url, label in links)
    (output_dir / "index.html").write_text(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)}</title><link rel="stylesheet" href="style.css"></head><body><main><h1>{html.escape(title)}</h1><p class="muted">Generated locally by SiteFoundry.</p><ul>{items}</ul></main></body></html>""", encoding="utf-8")
    (output_dir / "style.css").write_text("body{font:16px/1.65 system-ui,sans-serif;margin:0;background:#101827;color:#e7edf5}main{max-width:760px;margin:4rem auto;padding:0 1.2rem}a{color:#77d4c2}code,pre{background:#1d2a3b;border-radius:6px}code{padding:.1rem .3rem}pre{padding:1rem;overflow:auto}.muted{color:#9aabc0}", encoding="utf-8")
    return len(pages)

def main() -> int:
    parser = argparse.ArgumentParser(description="Build a static website from Markdown files.")
    parser.add_argument("source", type=Path, help="Directory containing .md files")
    parser.add_argument("-o", "--output", type=Path, default=Path("site"))
    parser.add_argument("--title", default="My Site")
    args = parser.parse_args()
    try:
        count = build(args.source, args.output, args.title)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(f"Built {count} page(s) in {args.output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
