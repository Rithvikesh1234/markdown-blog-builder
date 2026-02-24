"""Markdown Blog Builder - Generate static HTML from Markdown."""
import os, re
from pathlib import Path

TEMPLATE = """<!DOCTYPE html>
<html><head><meta charset="UTF-8"><title>{title}</title>
<style>body{{max-width:800px;margin:auto;padding:2rem;font-family:Georgia,serif;line-height:1.7;}}
h1{{color:#2d3436;}}pre{{background:#f4f4f4;padding:1rem;border-radius:6px;overflow:auto;}}</style>
</head><body>{body}</body></html>"""

def md_to_html(text):
    text = re.sub(r"^# (.+)$", r"<h1></h1>", text, flags=re.M)
    text = re.sub(r"^## (.+)$", r"<h2></h2>", text, flags=re.M)
    text = re.sub(r"^### (.+)$", r"<h3></h3>", text, flags=re.M)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong></strong>", text)
    text = re.sub(r"\*(.+?)\*", r"<em></em>", text)
    text = re.sub(r"`(.+?)`", r"<code></code>", text)
    text = re.sub(r"\[(.+?)\]\((.+?)\)", r'<a href="\2">\1</a>', text)
    paras = [f"<p>{p.strip()}</p>" for p in text.split("\n\n") if p.strip() and not p.strip().startswith("<h")]
    return text + "\n".join(paras)

def build(src="posts", out="public"):
    Path(out).mkdir(exist_ok=True)
    for f in Path(src).glob("*.md"):
        content = f.read_text(encoding="utf-8")
        title = re.search(r"^# (.+)$", content, re.M)
        title = title.group(1) if title else f.stem
        html = TEMPLATE.format(title=title, body=md_to_html(content))
        (Path(out) / f.with_suffix(".html").name).write_text(html, encoding="utf-8")
        print(f"Built: {f.name} -> {out}/{f.stem}.html")

if __name__ == "__main__":
    build()
