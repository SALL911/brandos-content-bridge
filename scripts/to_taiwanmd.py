"""把 articles/*.md 中標記 taiwanmd: true 的文章轉換為 Taiwan.md 投稿格式。

輸出到 taiwanmd-out/knowledge/<Category>/<檔名>.md，
frontmatter 只保留 Taiwan.md 接受的欄位，移除內部分發標記。
不做任何網路呼叫；上游 PR 由 workflow 或人工開啟。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARTICLES = ROOT / "articles"
OUT = ROOT / "taiwanmd-out" / "knowledge"
KEEP = ["title", "description", "date", "modified", "tags", "category",
        "subcategory", "author", "difficulty", "readingTime", "featured"]


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return {}, text
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith((" ", "-")):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, m.group(2)


def main() -> int:
    converted = 0
    for path in sorted(ARTICLES.glob("*.md")):
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        if meta.get("taiwanmd", "").lower() != "true":
            continue
        category = meta.get("category", "Economy").strip("'\"")
        dest = OUT / category / path.name
        dest.parent.mkdir(parents=True, exist_ok=True)
        fm = "\n".join(f"{k}: {meta[k]}" for k in KEEP if k in meta)
        dest.write_text(f"---\n{fm}\n---\n{body}", encoding="utf-8")
        print(f"converted {path.name} -> {dest.relative_to(ROOT)}")
        converted += 1
    print(f"done: {converted} article(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
